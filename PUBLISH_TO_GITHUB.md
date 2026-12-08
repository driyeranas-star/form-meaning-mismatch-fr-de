# Publish this repository on GitHub

1. Sign in to https://github.com/
2. Select **New repository**.
3. Repository name: `form-meaning-mismatch-fr-de`
4. Description: `A reproducible corpus-based pipeline for investigating potential dictionary coverage gaps in French and German.`
5. Choose **Public** if you want to share the research protocol and code.
6. Do not initialise with another README or license; both are already included.
7. Upload the contents of this folder, or use Git:

```bash
git init
git add .
git commit -m "Initial research pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/form-meaning-mismatch-fr-de.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

Before publishing, check that you have not added API keys, passwords, copyrighted corpus text, restricted dictionary dumps, or personal data. Keep actual corpus files out of the public repository unless their licences explicitly permit redistribution.

Suggested repository topics: `computational-lexicography`, `corpus-linguistics`, `polysemy`, `semantic-clustering`, `french`, `german`, `nlp`.
