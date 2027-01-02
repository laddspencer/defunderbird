## What and why

_<What does this change, and why? Link any issue it fixes, e.g. `Fixes #123`.>_

## Testing

_<How did you check it works? Steps, devices, screenshots for UI changes.>_

## Checklist

- [ ] Commit messages follow [Conventional Commits](https://github.com/laddspencer/defunderbird/blob/main/docs/contributing/git-commit-guide.md)
- [ ] Bug fixes include a test that fails without the fix
- [ ] `./gradlew :app-thunderbird:testFossDebugUnitTest :app-thunderbird:lintFossDebug detekt spotlessCheck` passes
