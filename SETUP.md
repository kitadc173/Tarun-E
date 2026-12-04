# Four separate auto-updating coding cards

Prepared for:
- GitHub: `kitadc173`
- LeetCode: `kitadc173`
- Codeforces: `kit26tarune`
- CodeChef: `tarun_arul`
- HackerRank: `kit30adc173`

## Publish
1. Extract this ZIP.
2. Open https://github.com/kitadc173/kitadc173. Create a **public** repository named exactly `kitadc173` if it does not exist.
3. Upload all extracted contents to the repository root. Preserve `.github/workflows/` and `assets/stats/`.
4. In Settings → Actions → General → Workflow permissions, enable **Read and write permissions**.
5. Open Actions → Refresh coding platform cards → Run workflow.
6. The cards then refresh daily at approximately 06:00 IST.

## Data sources and limitations
- LeetCode: public GraphQL profile accepted-problem count.
- Codeforces: official user-status API; counts distinct accepted problems across paginated submissions.
- CodeChef and HackerRank: best-effort parsing of public profile pages. Their page structure or access restrictions may prevent reliable extraction. The card displays `Not publicly available` rather than guessing.
- Daily refresh, not instant after each submission.
- No platform passwords or personal access tokens are included or required.
- GitHub may delay scheduled workflow starts during high load.
