# Publish your GitHub profile

This package has been prepared for **Kummara Lakshmi Srinivasulu** (GitHub username **Srinivasulusri**) using the resume details supplied. It includes a customized dark graphite/red engineering-themed README, original artwork, an offline HTML preview, and a daily graphics workflow.

## 1. Preview before uploading

1. Extract this ZIP into a new folder on your Windows computer.
2. Double-click `preview.html` to open the local preview in your browser.
3. Review the content and make sure your public email address and LinkedIn URL are correct. The file uses the resume values; your phone number and resume PDF are not included.
4. The analytics and snake images say "Waiting for first workflow run" until GitHub generates real data.

## 2. Create the profile repository

1. Sign in to [GitHub](https://github.com/).
2. Open [New repository](https://github.com/new).
3. Set repository name to **Srinivasulusri** — it must exactly match the username of the account.
4. Select **Public** and use the description "Data Science | AI/ML | Generative AI Portfolio".
5. Create the repository. If it already exists, use it instead of creating another.

GitHub requires a public repository with the same name as the account and a nonempty README.md at its root. [Official instructions](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme).

## 3. Upload the extracted files (recommended: GitHub Desktop)

1. Install [GitHub Desktop](https://desktop.github.com/) on Windows if you do not have it.
2. Sign in, click **File → Clone repository**, select Srinivasulusri/Srinivasulusri, and choose a local folder.
3. Open the cloned repository folder. Copy **all the contents** of the extracted ZIP folder there (not the outer folder itself). Preserve the directory structure. If an existing README is present, replace it only if you want this new version.
4. In GitHub Desktop, select all intended files, enter the summary "Create professional GitHub profile", click **Commit to main**, then **Push origin** or **Publish branch**.
5. The remote default branch should be **main**. If you use another, rename it main or update the workflow's branch and push target.

### Alternative: Upload with GitHub's website

Open your repository, choose **Add file → Upload files**, then drag the extracted README.md and the assets and scripts folders into the uploader (keep subfolders intact). Upload preview.html and SETUP.md if desired. Commit to main.

For the hidden workflow folder, choose **Add file → Create new file** and enter the full filename:

```
.github/workflows/profile.yml
```

Open the extracted profile.yml in Notepad, paste all its contents, then commit. If a workflow file was already uploaded at that exact path, no second copy is needed. Verify that the repository displays these paths:

```
README.md
assets/header.svg
assets/analytics-dark.svg
assets/analytics-light.svg
assets/snake-dark.svg
assets/snake-light.svg
scripts/update_analytics.py
.github/workflows/profile.yml
```

**Do not upload the ZIP itself.** GitHub must see the README.md and assets as individual files.

## 4. Activate your actual GitHub statistics and snake

1. Open repository **Actions**.
2. Select **Refresh profile graphics**.
3. If needed, click the enable-workflows button, then **Run workflow** → main → **Run workflow**.
4. After the workflow succeeds, refresh your profile. The graphics are updated daily and when the README/workflow/script changes.
5. If the commit step reports a permissions error, open repository **Settings → Actions → General → Workflow permissions**. If allowed for the repository, enable read/write permissions and save. If organization or branch-protection settings block automatic writes, use an allowed branch configuration instead. No personal access token is needed for the provided workflow.
6. If the GitHub API or contribution-snake action fails, review the Actions logs and re-run the workflow later. The initial waiting graphics are intentionally not fake statistics. The workflow queries public, owned, non-fork repositories; it is not a measure of your proficiency.

## 5. Share your URL

Your profile after publishing:

**https://github.com/Srinivasulusri**

Your profile README repository:

**https://github.com/Srinivasulusri/Srinivasulusri**

You can use the same profile URL in your resume, LinkedIn, and job applications.

## Personalization and notes

- The README sections and graphite/red theme are inspired by the reference repository at https://github.com/skuser404/skuser404. Custom artwork and text were independently authored for your own profile, not copied from the source profile.
- Project links were not invented. Once you publish each real project, edit the corresponding project in README.md to add its repository URL.
- The liver disease application is described as an educational project, not a clinically validated medical tool.
- The LinkedIn URL and email are copied from your resume. Verify them before uploading publicly.
- `preview.html` is an optional offline HTML preview of the profile, not a requirement for GitHub to render README.md. Keep it alongside assets when previewing; the live profile is driven by README.md.
- The contribution snake depends on the third-party open project [Platane/snk](https://github.com/Platane/snk), and uses GitHub Actions. The workflow was prepared and checked locally; it has not yet run on your repository.
