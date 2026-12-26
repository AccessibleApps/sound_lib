Goal: Run the whole test suite in CI and audit the workflows with zizmor.

Plan: "improve CI for the packages you can with your own prs and merge them"
- [x] Run all of tests/ on Windows with `uv run --no-project --with pytest==7.4.4 --with . python -m pytest -v tests`. Done when it passes on 64-bit Python 3.7 and 3.14. | Evidence: 16 passed locally on 3.7.9 and on 3.14.8.
- [x] Fix every workflow and Dependabot finding from `uvx zizmor@1.33.1 .`. Done when it reports no findings. | Evidence: "No findings to report" in offline mode.
- [ ] Confirm the hosted jobs with `gh pr checks --watch`. Done when the Ubuntu, both Windows and zizmor jobs pass on the pull request.

State: ci.yml has a Windows job for all of tests/ on Python 3.7 and 3.14, and a zizmor job. release.yml actions are pinned, with no persisted credentials and no cache.
Decisions and why: Windows, because importing sound_lib.stream there loads the bundled BASS DLLs. The tests mock the BASS calls, so no audio device is needed. setup-python supplies the interpreters because uv has no Python 3.7 download for Windows. Dependabot entries have a 7-day cooldown because zizmor requires it.
Surprises: zizmor-action audits the whole repository, including dependabot.yml, not only the workflows.
Next step: Confirm the hosted jobs on the pull request.
