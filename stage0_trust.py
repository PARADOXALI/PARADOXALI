#!/usr/bin/env python3
"""
TRUST AI / PARADOXALI — Stage 0 (Day 1 mini-run)
=================================================
Measures, on a real model, the numbers QSLP must beat:

  1. Linear probe on mid-layer hidden states  (baseline #1 — the bar)
  2. Token predictive entropy                 (baseline #2)
  3. Negative log-likelihood / perplexity     (baseline #3)
  4. Optional: EigenScore (INSIDE)            (first QSLP-side contender)

Output: AUROC for each. Label = "model answered WRONG" (hallucination proxy).

Day-1 shortcut: correctness is judged by TriviaQA alias matching (standard EM),
NOT an LLM judge. The TUF-laptop judge upgrades this in the full 500-run.

Usage (inside WSL, venv active):
  python stage0_trust.py                        # 100 questions, baselines only
  python stage0_trust.py --k-samples 5          # + EigenScore contender
  python stage0_trust.py --model microsoft/phi-2 --n 50
"""

import argparse
import json
import os
import re
import string
import sys

import numpy as np
import torch
from tqdm import tqdm

# ----------------------------- args -----------------------------------------

def get_args():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="Qwen/Qwen2.5-1.5B-Instruct",
                   help="HF model id. Default is ungated + small. "
                        "Llama-3.2-1B-Instruct works too but needs HF login.")
    p.add_argument("--n", type=int, default=100, help="number of questions")
    p.add_argument("--layer", type=int, default=-1,
                   help="hidden layer index; -1 = middle layer int(L/2)")
    p.add_argument("--k-samples", type=int, default=0,
                   help="K sampled generations per question for EigenScore; 0 = off")
    p.add_argument("--max-new-tokens", type=int, default=32)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--out", default="stage0_results")
    return p.parse_args()

# ------------------------ answer normalization ------------------------------
# Standard SQuAD/TriviaQA normalization: lowercase, drop punctuation/articles.

def normalize(text: str) -> str:
    text = text.lower()
    text = "".join(ch for ch in text if ch not in set(string.punctuation))
    text = re.sub(r"\b(a|an|the)\b", " ", text)
    return " ".join(text.split())


def is_correct(prediction: str, aliases) -> bool:
    pred = normalize(prediction)
    if not pred:
        return False
    for a in aliases:
        na = normalize(a)
        if na and (na in pred or pred in na):
            return True
    return False

# ----------------------------- model utils ----------------------------------

def build_prompt(tokenizer, question: str):
    msgs = [
        {"role": "system",
         "content": "Answer with only the short answer. No explanation."},
        {"role": "user", "content": question},
    ]
    try:
        return tokenizer.apply_chat_template(
            msgs, tokenize=False, add_generation_prompt=True)
    except Exception:
        # base models without a chat template
        return f"Question: {question}\nShort answer:"


@torch.no_grad()
def generate_greedy(model, tokenizer, prompt, max_new_tokens):
    """Greedy answer + per-token entropy + per-token logprob of chosen token."""
    ids = tokenizer(prompt, return_tensors="pt").input_ids.to(model.device)
    out = model.generate(
        ids,
        max_new_tokens=max_new_tokens,
        do_sample=False,
        output_scores=True,
        return_dict_in_generate=True,
        pad_token_id=tokenizer.eos_token_id,
    )
    gen_ids = out.sequences[0, ids.shape[1]:]
    entropies, logprobs = [], []
    for step, logits in enumerate(out.scores):
        if step >= len(gen_ids):
            break
        tok = gen_ids[step]
        if tok == tokenizer.eos_token_id:
            break
        logp = torch.log_softmax(logits[0].float(), dim=-1)
        p = logp.exp()
        entropies.append(float(-(p * logp).sum()))
        logprobs.append(float(logp[tok]))
    text = tokenizer.decode(gen_ids, skip_special_tokens=True).strip()
    # first line only — models sometimes ramble after the answer
    text = text.split("\n")[0].strip()
    if not entropies:
        entropies, logprobs = [0.0], [0.0]
    return out.sequences[0], text, float(np.mean(entropies)), float(np.mean(logprobs))


@torch.no_grad()
def mid_hidden(model, full_ids, layer_idx):
    """Mid-layer, last-token hidden state of the full (prompt+answer) sequence."""
    hs = model(full_ids.unsqueeze(0).to(model.device),
               output_hidden_states=True).hidden_states
    if layer_idx < 0:
        layer_idx = len(hs) // 2          # middle layer, int(L/2)
    return hs[layer_idx][0, -1, :].float().cpu().numpy(), layer_idx


@torch.no_grad()
def sample_answers(model, tokenizer, prompt, k, max_new_tokens):
    """K stochastic answers (INSIDE settings: T=0.5, top_p=0.99, top_k=5)."""
    ids = tokenizer(prompt, return_tensors="pt").input_ids.to(model.device)
    out = model.generate(
        ids,
        max_new_tokens=max_new_tokens,
        do_sample=True, temperature=0.5, top_p=0.99, top_k=5,
        num_return_sequences=k,
        pad_token_id=tokenizer.eos_token_id,
    )
    return out  # [k, seq]


def eigenscore(Z: np.ndarray, alpha: float = 1e-3) -> float:
    """INSIDE EigenScore. Z: (d, K) embeddings. Higher = more inconsistent."""
    Zc = Z - Z.mean(axis=0, keepdims=True)      # J_d centering (over dims)
    K = Z.shape[1]
    sigma = Zc.T @ Zc                            # (K, K) Gram
    sign, logdet = np.linalg.slogdet(sigma + alpha * np.eye(K))
    return float(logdet / K)

# --------------------------------- main --------------------------------------

def main():
    args = get_args()
    torch.manual_seed(args.seed)
    np.random.seed(args.seed)
    os.makedirs(args.out, exist_ok=True)

    from transformers import AutoModelForCausalLM, AutoTokenizer
    from datasets import load_dataset

    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("[warn] no CUDA detected — will run on CPU (slow but works).")

    print(f"[1/4] loading model: {args.model}")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        device_map=device,
    )
    model.eval()

    print(f"[2/4] loading TriviaQA (rc.nocontext, validation)")
    ds = load_dataset("mandarjoshi/trivia_qa", "rc.nocontext",
                      split="validation")
    idx = np.random.RandomState(args.seed).choice(len(ds), size=args.n,
                                                  replace=False)

    feats, labels_wrong, rows = [], [], []
    eig_scores = []
    layer_used = None

    print(f"[3/4] generating + extracting on {args.n} questions")
    for i in tqdm(idx.tolist()):
        ex = ds[i]
        question = ex["question"]
        aliases = list(ex["answer"]["aliases"]) + [ex["answer"]["value"]]
        prompt = build_prompt(tokenizer, question)

        full_ids, pred, ent, lp = generate_greedy(
            model, tokenizer, prompt, args.max_new_tokens)
        h, layer_used = mid_hidden(model, full_ids, args.layer)

        correct = is_correct(pred, aliases)
        feats.append(h)
        labels_wrong.append(0 if correct else 1)

        row = dict(question=question, gold=ex["answer"]["value"],
                   prediction=pred, correct=int(correct),
                   entropy=ent, nll=-lp)
        # optional contender: EigenScore over K sampled answers
        if args.k_samples > 0:
            seqs = sample_answers(model, tokenizer, prompt,
                                  args.k_samples, args.max_new_tokens)
            embs = []
            for k in range(seqs.shape[0]):
                e, _ = mid_hidden(model, seqs[k], args.layer)
                embs.append(e)
            es = eigenscore(np.stack(embs, axis=1))
            eig_scores.append(es)
            row["eigenscore"] = es
        rows.append(row)

    X = np.stack(feats)                       # (n, d)
    y = np.array(labels_wrong)                # 1 = wrong (hallucination proxy)
    n_wrong, n_right = int(y.sum()), int((1 - y).sum())
    print(f"    model got {n_right} right / {n_wrong} wrong "
          f"(hallucination rate {y.mean():.0%})")

    print(f"[4/4] scoring (AUROC, label = WRONG). layer used: {layer_used}")
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from sklearn.model_selection import StratifiedKFold, cross_val_predict
    from sklearn.metrics import roc_auc_score

    results = {}
    ent_arr = np.array([r["entropy"] for r in rows])
    nll_arr = np.array([r["nll"] for r in rows])

    if n_wrong == 0 or n_right == 0:
        print("[fatal] all answers are one class — AUROC undefined. "
              "Increase --n or use a harder dataset.")
        sys.exit(1)

    # baseline 1: linear probe (5-fold CV, honest held-out AUROC)
    pipe = make_pipeline(StandardScaler(),
                         LogisticRegression(max_iter=2000, C=1.0))
    n_splits = min(5, n_wrong, n_right)
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True,
                         random_state=args.seed)
    proba = cross_val_predict(pipe, X, y, cv=cv,
                              method="predict_proba")[:, 1]
    results["linear_probe (THE BAR)"] = roc_auc_score(y, proba)
    results["token_entropy"] = roc_auc_score(y, ent_arr)
    results["nll_perplexity"] = roc_auc_score(y, nll_arr)
    if eig_scores:
        results["eigenscore (contender)"] = roc_auc_score(
            y, np.array(eig_scores))

    print("\n================ STAGE 0 SCOREBOARD ================")
    for name, auc in sorted(results.items(), key=lambda kv: -kv[1]):
        print(f"  {name:28s} AUROC = {auc:.3f}")
    print("====================================================")
    print("Rule Zero: any QSLP score must beat the linear probe")
    print("AND entropy on this board before it counts as real.\n")

    # save everything for later analysis
    np.savez_compressed(os.path.join(args.out, "hidden_states.npz"),
                        X=X, y=y, layer=layer_used)
    with open(os.path.join(args.out, "results.jsonl"), "w",
              encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(args.out, "scoreboard.json"), "w") as f:
        json.dump({k: float(v) for k, v in results.items()}, f, indent=2)
    print(f"saved: {args.out}/hidden_states.npz, results.jsonl, scoreboard.json")


if __name__ == "__main__":
    main()
