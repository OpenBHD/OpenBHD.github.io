# Privacy policy

Last updated 31 December 2026

This policy covers the OpenBHD website, software and community channels. You can play solo and edit missions without an OpenBHD account. **Sending a crash report is always your choice.**

## Website {#website}

GitHub Pages hosts this site. [GitHub logs visitors' IP addresses for security](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages), including visits while signed out. The [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) explains how GitHub handles request and account data.

OpenBHD adds no advertising, analytics cookies or tracking pixels. This site serves its own fonts, icons and screenshots. The gallery and roadmap filters run in your browser. Following an external link connects you to the destination site.

## Launcher {#launcher}

The launcher remembers your game folder so you can open it again. Windows stores the path in your user registry. Linux stores preferences including the last host address, mission, player count and display options in `openbhd/launcher.json` under your configuration directory, usually `~/.config`.

Opening the retail LAN browser sends discovery requests on your local network. Hosts can see the requesting address. The launcher displays replies with server names, addresses and player counts. Joining a game connects to the selected host.

## Updates and downloads {#updates}

**Updates are manual.** Opening the launcher's **Updates** menu reads installed versions locally. Selecting a component to install, update or reinstall starts GitHub CLI. The launcher does not poll for updates in the background. Flatpak builds disable this updater.

The launcher passes GitHub CLI the project repository, release and asset names, expected build workflow and revision information. The CLI requests release metadata, the tagged commit, a matching download when needed and verification records from GitHub. These requests can reveal your IP address, signed-in account, chosen component, operating system and artifact digest to GitHub. The updater does not upload your game folder, settings, saves or server list.

[GitHub CLI manages sign-in](https://cli.github.com/manual/gh_auth_login). It normally uses the system credential store and can fall back to a plain text file. Check the location with `gh auth status`. The launcher does not ask for or save a GitHub password or token. Nightly downloads use GitHub sign-in in your browser.

The updater keeps installed versions in your local user data directory. See [update instructions](docs.html#updates) for the paths and verification steps.

Source builds can fetch dependencies from other projects. A container pull contacts the registry you select. Those services receive the requesting IP address and information about the requested file or image.

## Engine and multiplayer {#engine}

The client reads game files from your installation. Settings and solo saves stay on the device. Saves can include recorded inputs, mission progress and a preview image. You can remove them from `%LOCALAPPDATA%\BHD64\Saves` on Windows or `BHD64/Saves` in your Linux state directory, usually `~/.local/state`. Back them up first.

In multiplayer, the host receives your network address and gameplay inputs. Players exchange the state needed to run the match, including player slots and scores. The native game connection is unencrypted and does not authenticate players. Use a trusted LAN or private VPN.

## Dedicated server {#server}

The operator can see connection addresses, player slots, scores and rejected input counts. A ban stores an IPv4 address in `bans.txt` until the operator removes it. Console output may also be recorded by the operator's service manager or hosting provider.

The server controller keeps up to 100 round summaries in `rounds.json`. They include match times, maps, roster sizes, results, input rejection counts and competitive scores by slot. These summaries omit player addresses. Administrators can request them through the optional remote console. To clear the history, stop the controller and delete that file.

If you join a community server, ask its operator about logs, backups and removal. An independent host controls its own records. The OpenBHD team cannot remove them remotely.

## Editor and mods {#editor}

The mission editor runs a local service and opens it in your browser. Keep its session URL private. Projects, scripts, captures and exports can contain your own work or local details. Check the files before sharing a package.

The optional MCP server is off by default. An agent you connect can inspect mission data, capture views and edit projects. Its client may forward data to a model provider. Review the client's permissions and provider settings before connecting.

The Weapons installer creates a separate local game copy with its own profile and saves. Third-party mods, the original game and external hosting panels may have separate network and storage behaviour.

## Crash reports {#reports}

The native launcher, client and dedicated host can record one local fault category. A later crash can replace it. **No report goes to Sentry until you choose Send for that report.** The server operator must request a review manually. Players joining a server cannot submit the host's marker.

The report contains a random event ID, program, operating system, CPU architecture, fault category, platform and severity. It excludes logs, personal paths, account names, server addresses, stack traces, memory dumps and game files.

Sentry receives your network IP address when accepting a report. OpenBHD enables IP scrubbing in its Sentry projects. Approximate location may still be inferred. Project maintainers use submitted reports to investigate crashes. Sentry retains submitted events according to the project's retention settings. Clearing a local marker cannot withdraw a report already sent. See [Sentry's privacy policy](https://sentry.io/privacy/) for information about the service.

Choose **Later** to keep the marker locally or **Discard** to clear it. Set `OPENBHD_CRASH_REPORTS=0` before startup to disable capture, review and sending. Existing markers remain. See [crash report controls](docs.html#reports) for file locations and terminal commands. Operating system crash services have their own settings.

## Self-hosted forums {#forums}

[OpenBHD Forums](https://github.com/OpenBHD/OpenBHD-Forums) is software that communities can host themselves. This website does not register forum accounts. Check the operator's privacy notice before joining a particular forum.

### Accounts and posts

A forum can store your username, profile, password hash, optional email address, watched threads, posts and uploaded files. Your profile and posts are visible to people with access to those pages. Your email address is hidden from other members, but a badge can show that you verified it. Review attachments for personal details before posting.

### Sessions and moderation

The forum uses cookies for sign-in and security. Session records include IP address and browser information. Sessions expire after seven days of inactivity or 30 days from sign-in by default. The operator can change these limits.

Administrators can keep moderation actions, bans and security events. The default audit log has no automatic expiry. Operators can set a retention period. Database backups, server logs and copies of posts can outlast the live records.

### Email and optional services

SMTP delivery is off by default. When enabled, the operator's mail relay receives the recipient address and message content. Messages can include verification, recovery or two-factor codes, sign-in alerts, watched thread updates and digests.

If you enable browser notifications, the forum stores a push subscription and uses your browser's push service. If you sign in through an external identity provider, that provider processes the login and shares account information with the forum. Ask the operator which providers it uses.

### Export and removal

Under **Settings > Your data**, request an export or delete your account. Protect the export because it can contain addresses and session details. Account deletion removes sessions and account links. Existing posts remain under a deleted author. Contact the operator about removing individual posts, attachments, audit records or backups.

## GitHub and support {#support}

Public issues, discussions and pull requests can show your account name, posts, attachments and commit metadata. Others can copy those materials. Remove private addresses, local paths, keys and personal details from screenshots or logs before posting.

GitHub handles accounts and moderation tools on GitHub. Other forums and chat services have their own policies. Contact the service or moderator that hosts a post to request removal.

Emailing the project shares your sender address, message and attachments with maintainers and our mail provider. We use these details to respond to your request. Report security problems through the repository's private reporting process.

## Contact and removal {#contact}

Email [openbhd@fastmail.com](mailto:openbhd@fastmail.com) with the affected service, a link or approximate date and the change you want. For crash reports, include the program and approximate submission time. The report contains no account identifier, so locating a specific submission may be difficult. Do not send passwords, private keys or game archives.

We publish changes to this policy here. The [revision history](https://github.com/OpenBHD/OpenBHD.github.io/commits/master/docs/privacy.md) records when the wording changed.
