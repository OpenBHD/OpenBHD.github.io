# Privacy policy

Last updated 31 December 2026

This policy covers the OpenBHD website, software and community channels. You can play solo and edit missions without an OpenBHD account. **Sending a crash report is always your choice.**

## Website {#website}

GitHub Pages hosts this site. [GitHub logs visitors' IP addresses for security](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages), including visits while signed out. The [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) explains how GitHub handles request and account data.

OpenBHD adds no advertising, analytics cookies or tracking pixels. This site serves its own fonts, icons and screenshots. The gallery and roadmap filters run in your browser. Following an external link connects you to the destination site.

## Launcher {#launcher}

The launcher remembers your game folder so you can open it again. Windows stores the path in your user registry. Linux stores preferences including the last host address, mission, player count and display options in `openbhd/launcher.json` under your configuration directory, usually `~/.config`.

Looking for original game servers sends discovery requests on your local network. Hosts can see the requesting address. The launcher displays replies with server names, addresses and player counts. Joining a game connects to the selected host.

## Updates and downloads {#updates}

**Updates are manual.** Opening the launcher's **Updates** menu reads installed versions locally. Selecting a component to install, update or reinstall starts GitHub CLI. The launcher does not poll for updates in the background. Flatpak builds disable this updater.

The launcher asks GitHub for release details, downloads and proof that the files came from the project. GitHub can see your IP address, account, operating system, which program you chose and a fingerprint of the download. The updater does not upload your game folder, settings, saves or server list.

[GitHub CLI manages sign-in](https://cli.github.com/manual/gh_auth_login). It normally uses the system credential store and can fall back to a plain text file. Check the location with `gh auth status`. The launcher does not ask for or save a GitHub password or token. Nightly downloads use GitHub sign-in in your browser.

The updater keeps installed versions in your local user data directory. See [update instructions](docs.html#updates) for nightly builds.

Source builds can fetch dependencies from other projects. A container pull contacts the registry you select. Those services receive the requesting IP address and information about the requested file or image.

## Engine and multiplayer {#engine}

The client reads game files from your installation. Settings and solo saves stay on the device. Saves can include recorded inputs, mission progress and a preview image. You can remove them from `%LOCALAPPDATA%\BHD64\Saves` on Windows or `BHD64/Saves` in your Linux state directory, usually `~/.local/state`. Back them up first.

In multiplayer, the host receives your network address and gameplay inputs. Players exchange the state needed to run the match, including player slots and scores. The native game connection is unencrypted and does not authenticate players. Use a trusted LAN or private VPN.

## Dedicated server {#server}

The operator can see connection addresses, player slots, scores and rejected input counts. A ban stores an IPv4 address in `bans.txt` until the operator removes it. Console output may also be recorded by the operator's service manager or hosting provider.

The server controller keeps up to 100 round summaries in `rounds.json`. They include match times, maps, roster sizes, results, input rejection counts and competitive scores by slot. These summaries omit player addresses. Administrators can request them through the optional remote console. To clear the history, stop the controller and delete that file.

If you join a community server, ask its operator about logs, backups and removal. An independent host controls its own records. The OpenBHD team cannot remove them remotely.

## Community chat {#chat}

The Fluxer invite opens an external service. The site loads the chat icon locally. Visiting the invite or joining the community is covered by [Fluxer’s privacy policy](https://fluxer.com/privacy).

## Editor and mods {#editor}

The desktop editor reads local game files and writes the missions and scripts you save. It stores your appearance preference in your operating system’s application data folder. Copying script text puts it on the system clipboard. Your operating system may keep or sync clipboard history. Check scripts and screenshots for personal information before sharing them.

Local history is optional. It keeps copies of selected project files on your computer, including earlier versions of files you change or remove. The editor does not push this history to a server.

Editor crash reports are off by default. If you enable capture in a supported build, the editor may save a crash category for review on the next launch. Only **Send report** shares the category, application, operating system, processor architecture and a random event ID with Sentry. Sentry receives the connection IP address. No project files or memory dumps are attached. Choose **Discard** to delete the local marker.

The Weapons installer creates a separate local game copy with its own profile and saves. Third-party mods, the original game and external hosting panels may have separate network and storage behaviour.

## Crash reports {#reports}

The native launcher, client and dedicated host can record one local fault category. A later crash can replace it. **No report goes to Sentry until you choose Send for that report.** The server operator must request a review manually. Players joining a server cannot submit the host's marker.

The report contains a random event ID, program, operating system, CPU architecture, fault category, platform and severity. It excludes logs, personal paths, account names, server addresses, stack traces, memory dumps and game files.

Sentry receives your network IP address when accepting a report. OpenBHD enables IP scrubbing in its Sentry projects. Approximate location may still be inferred. Project maintainers use submitted reports to investigate crashes. Sentry retains submitted events according to the project's retention settings. Clearing a local marker cannot withdraw a report already sent. See [Sentry's privacy policy](https://sentry.io/privacy/) for information about the service.

Choose **Later** to keep the marker locally or **Discard** to clear it. Set `OPENBHD_CRASH_REPORTS=0` before startup to disable capture, review and sending. Existing markers remain. See [crash report controls](docs.html#reports) for the review screen. Operating system crash services have their own settings.

## GitHub and support {#support}

Public issues, discussions and pull requests can show your account name, posts, attachments and commit metadata. Others can copy those materials. Remove private addresses, local paths, keys and personal details from screenshots or logs before posting.

GitHub handles accounts and moderation tools on GitHub. Other community services have their own policies. Contact the service or moderator that hosts a post to request removal.

Emailing the project shares your sender address, message and attachments with maintainers and our mail provider. We use these details to respond to your request. Report security problems through the repository's private reporting process.

## Contact and removal {#contact}

Email [openbhd@fastmail.com](mailto:openbhd@fastmail.com) with the affected service, a link or approximate date and the change you want. For crash reports, include the program and approximate submission time. The report contains no account identifier, so locating a specific submission may be difficult. Do not send passwords, private keys or game archives.

We publish changes to this policy here. The [revision history](https://github.com/OpenBHD/OpenBHD.github.io/commits/master/docs/privacy.md) records when the wording changed.
