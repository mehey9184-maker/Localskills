# Publish LocalSkills to GitHub

Target repository: `mehey9184-maker/LocalSkills`.

The connected GitHub tool in this session can read existing repositories and create/update files in an existing repository, but it does not expose the GitHub repository-creation operation. The target name was checked and does not currently resolve as an existing repository.

Once an empty repository named `LocalSkills` exists under `mehey9184-maker`, the collection can be pushed from a local checkout using:

```powershell
# Extract LocalSkills.zip, then open PowerShell in the extracted LocalSkills folder.
git init
git branch -M main
git add .
git commit -m "Add LocalEats skills collection"
git remote add origin https://github.com/mehey9184-maker/LocalSkills.git
git push -u origin main
```

Create it as **Private** initially because it contains internal operating strategy and copied owner-specific project instructions. Visibility can be changed deliberately later.

Do not create or upload the skills into either application repository. `LocalSkills` is a separate collection repository.
