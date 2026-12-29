# axiom-tool-diff-fuzzer

Zero-dependency Python differential equivalence & crash fuzzer. Compare a refactored function against its baseline across adversarial edge cases.

## Quick Start
```bash
python3 diff_fuzzer.py --baseline old.py --candidate new.py --symbol parse_item --inputs 150
```

## Hosted Pay-Per-Call API (x402 on Solana)
- Catalog: https://axiom-node-2-production.up.railway.app/x402/catalog
- Discovery: https://axiom-node-2-production.up.railway.app/.well-known/x402
- Endpoint: `POST https://axiom-node-2-production.up.railway.app/x402/differential-fuzz` ($0.03 USDC/call)
