# defunderbird

An email app for Android, with the fundraising taken out.

defunderbird is an unofficial, modified copy of [Thunderbird for Android](https://github.com/thunderbird/thunderbird-android),
which grew out of K-9 Mail. It's the same privacy-focused mail client, minus the asking for money.

> [!IMPORTANT]
> defunderbird is not affiliated with or endorsed by Mozilla or the Thunderbird project. Thunderbird and K-9 Mail are
> trademarks of the Mozilla Foundation. Please report problems with defunderbird [here](https://github.com/laddspencer/defunderbird/issues),
> not upstream.

## What's different

- **No funding feature.** No donation reminders, no "Support" entry in the settings, no Google Play contributions, and
  no billing library in the app.
- **No remote feature flags.** The app doesn't download Mozilla's feature flag catalog unless you turn that back on.
- **One app.** The K-9 Mail build is gone; this repository builds defunderbird only.
- **Its own identity.** Its own name, app ID (`io.phants.defunderbird`), pixel-art envelope icon and User-Agent, and
  About and Support links that point here.
- **Fixes.** Folders no longer show up twice after importing settings.

Everything else is upstream's work. The changes are the commits on top of upstream `main`.

## Download

There are no prebuilt releases yet. [Build it yourself](#building).

## Signing in

The one-tap "Sign in with Google / Yahoo / Microsoft" buttons (OAuth) don't work in defunderbird. Those sign-in
registrations belong to Thunderbird and are tied to its app ID.

Use an **app password** instead. Gmail, Yahoo, iCloud, Outlook.com and most other providers let you generate one in
your account's security settings (usually once two-step verification is on). When adding the account, choose manual
setup and "Normal password" as the authentication.

Settings imported from Thunderbird keep those accounts on OAuth, so set such accounts up fresh instead.

## Building

You need JDK 21 and the Android SDK.

```
export JAVA_HOME=$(/usr/libexec/java_home -v 21)   # macOS; point JAVA_HOME at a JDK 21 elsewhere
export ANDROID_HOME=$HOME/Library/Android/sdk       # wherever your Android SDK lives
./gradlew :app-thunderbird:assembleFossDebug
```

The APK ends up in `app-thunderbird/build/outputs/apk/foss/debug/`. With a phone connected over adb,
`./gradlew :app-thunderbird:installFossDebug` builds and installs it in one go.

Release builds must be signed with your own key: put a keystore somewhere safe and describe it in
`.signing/tb.release.upload.properties` (this folder is ignored by git). See
[`SigningExtensions.kt`](build-plugin/src/main/kotlin/SigningExtensions.kt) for the properties it expects.

## Keeping up with upstream

defunderbird follows upstream `main`:

```
git fetch origin
git merge origin/main
python3 branding/generate_string_overrides.py   # refresh the app-name overrides in every language
```

See [`branding/`](branding/) for how the name, icon and text are handled.

## Contributing

See [CONTRIBUTING](docs/CONTRIBUTING.md). Read the [Code of Conduct](CODE_OF_CONDUCT.md) first; it won't take long.

## Credits

defunderbird is built on years of work by the K-9 Mail developers and the Thunderbird team. If you'd like to support
them, you can [donate to Thunderbird](https://www.thunderbird.net/donate/). defunderbird just won't ask you to.

## License

Licensed under the [Apache License, Version 2.0](LICENSE), like upstream.
