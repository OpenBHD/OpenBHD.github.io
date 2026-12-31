# Field manual

Install **Delta Force: Black Hawk Down** first. Install **Team Sabre** for the expansion missions. Keep your source folders outside the game directory and back up your saves. Both campaigns are in development.

## Nightly builds {#nightly}

Nightly artifacts are experimental. The client, launcher and dedicated server have no stable releases yet. The [launcher updater](#updates) only installs stable releases.

Sign in to GitHub and choose a run where **build** and **attest** succeeded. Download its artifact and extract the outer ZIP. Check the [build provenance](https://cli.github.com/manual/gh_attestation_verify) of each package before opening it. For example, from the extracted launcher download on Windows, run

```bat
gh attestation verify OpenBHD-Portable-x64.zip --repo OpenBHD/OpenBHD-Launcher
```

Check the workflow and commit against your chosen run. Stop if verification fails. On Linux, run `sha256sum -c SHA256SUMS` to check the complete set. On Windows, use `Get-FileHash` in PowerShell and compare the SHA256 value with `SHA256SUMS`.

- [Client and editor](https://github.com/OpenBHD/OpenBHD/actions/workflows/nightly.yml) for Windows and Linux x64. Extract the archive for your system and rename the BHD-Editor folder to **OpenBHD**.
- [Launcher](https://github.com/OpenBHD/OpenBHD-Launcher/actions/workflows/nightly.yml) for Windows and Linux. Extract its files into **OpenBHD-Launcher**.
- [Dedicated server](https://github.com/OpenBHD/OpenBHD-Server/actions/workflows/nightly.yml) for hosting. Extract the archive for your system to get **OpenBHD-Server**.
- [Renderer](https://github.com/OpenBHD/OpenBHD-Renderer/actions/workflows/nightly.yml) for the original Windows game. OpenBHD client builds for Windows and Linux already include Vulkan support.

Keep these folders beside one another. See [Launcher setup](#launcher) for desktop dependencies. Nightlies are development builds. Each project checks for changes daily and keeps artifacts for 14 days. A skipped build means that commit already passed.

## Build with Docker {#docker}

Use Docker Buildx with Linux containers. From the root of the [engine checkout](https://github.com/OpenBHD/OpenBHD), run

```sh
docker buildx build --platform linux/amd64 -f Dockerfile.build --output type=local,dest=dist/docker .
```

Extract the client and editor ZIP for your system from `dist/docker`. The build needs internet access. Keep game data outside the build directory.

For the other projects, see the [launcher build](https://github.com/OpenBHD/OpenBHD-Launcher/blob/master/DOCKER.md), [server bundles](https://github.com/OpenBHD/OpenBHD-Server/blob/master/DOCKER.md#build-desktop-bundles) and [renderer build](https://github.com/OpenBHD/OpenBHD-Renderer/blob/master/DOCKER.md).

## Build on Windows {#windows}

Install Git and Python 3.13 with the Python launcher. In Visual Studio Installer, choose **Desktop development with C++** and include the Windows SDK. Open the **x64 Native Tools Command Prompt** in your projects folder.

```bat
git clone https://github.com/OpenBHD/OpenBHD.git
git clone https://github.com/OpenBHD/OpenBHD-Renderer.git
cd OpenBHD
py -3 -m pip install Pillow
py -3 native\fetch_vulkan_msvc.py
set BHD_VULKAN=1
build.cmd
dist\native\BHD64.exe
```

Select the original `dfbhd.exe` when prompted. For enhanced graphics, close the client and run `dist\native\Enhanced.cmd`.

Run the SDK download once. Keep `SDL3.dll` and `SDL3-LICENSE.txt` beside `BHD64.exe`. For a standalone software build, skip the renderer and SDK downloads and run `set BHD_VULKAN=0` before `build.cmd`.

## Build on Linux {#linux}

On Ubuntu 26.04, install a Vulkan driver for your GPU. Then install the build tools and clone both repositories into the same directory.

```sh
sudo apt install git g++ make pkg-config python3-pil libsdl3-dev glslang-tools libcurl4-openssl-dev
git clone https://github.com/OpenBHD/OpenBHD.git
git clone https://github.com/OpenBHD/OpenBHD-Renderer.git
cd OpenBHD
BHD_VULKAN=1 sh native/build_linux.sh
dist/native/BHD64 --enhanced "$HOME/Games/Delta Force Black Hawk Down" BH13
```

Replace the example path with your game folder. The x64 client runs directly on Wayland and X11. Use **F** for the map, **F5** to save, **F9** to load and **F11** for fullscreen. The Windows settings and save browser are still separate.

With Vulkan enabled, both clients keep the scene on the GPU through lighting, reflections, particles, night vision and weapon optics. The CPU prepares visible geometry, terrain samples, wave data and HUD artwork. The native client runs without the Windows bridge.

Set `BHD_MESHES=cpu` to compare software geometry with the same Vulkan display. On older GPUs, set `BHD_VIDEO=opengl` for OpenGL 2.1 presentation and filtering with CPU scene rendering. Use `BHD_VIDEO=software` for software display. For a software build, skip the renderer checkout and run `BHD_VULKAN=0 sh native/build_linux.sh`. Set `BHD_MUTE=1` to silence game audio.

## First mission {#controls}

Leave the mission code out to open the main menu. Under **Single Player**, use Left and Right to switch campaigns and Enter to play. Start on Weapons Range South to check movement and aiming. Press **Esc** to pause solo play. Under **Options**, choose **Sound** to adjust voice, effects and ambience or switch to headphones or surround sound.

On Windows, campaign missions started directly from the command line open on the map. Press **F** to enter first person and **B** to read the briefing.

- Move with **WASD**. Hold the right mouse button to aim. Left click to fire and press **R** to reload.
- Use **G** at a mounted gun. Press **E** to leave a vehicle when safe.
- On Windows, press **F10** for resolution, night vision and mouse settings. Choose **Native** for desktop resolution. Press **F11** to toggle borderless mode.
- In solo play, **F5** saves, **F8** on Windows opens the mission slots and **F9** loads the latest native save. **F6** restarts the mission.

Keep original mission saves separate. The [retail save tests](https://github.com/OpenBHD/OpenBHD/blob/master/native/RETAIL_SAVES.md) cover selected fields. Full mission state transfer is unverified.

- [All controls and save behaviour](https://github.com/OpenBHD/OpenBHD/blob/master/native/README.md)
- [Display, mouse and supersampling settings](https://github.com/OpenBHD/OpenBHD/blob/master/native/DISPLAY.md)
- [Sound settings](https://github.com/OpenBHD/OpenBHD/blob/master/native/AUDIO.md)

## Mission editor {#editor}

Build the client first. From your OpenBHD checkout, use the commands for your system and replace the example path with the folder containing `dfbhd.exe`.

### Windows

```bat
editor\build.cmd
py -3 editor\editor.py "C:\Games\Delta Force Black Hawk Down"
```

### Linux

```sh
sh editor/build.sh
python3 editor/editor.py "$HOME/Games/Delta Force Black Hawk Down"
```

Keep the terminal open while editing in the browser. Choose **File > Open** to keep an existing mission's objects and scripts. Choose **File > New** to start with the terrain alone. Use **File > Save project** before playtesting.

### Terrain and objects

Choose **Tools > Terrain and water** to shape the ground. Shift-click to sample the terrain before painting. Check the bases of buildings, waypoints and player starts after each change. Press **Ctrl+Z** to undo a stroke. The water level applies to the whole map.

![Ground layers and brush radius beside a riverside settlement](manual/ground.webp "The yellow circle shows where the next stroke will land.")

Use **Window > Dual cameras** to inspect the same object from two angles. Double-click a library entry to preview its model. Open **Assets** to inspect UVs or paint a texture. Export the result before changing maps.

![The texture editor displaying a vehicle texture and its colour histogram](manual/paint.webp "Check the painted tile at full size before exporting a PNG.")

- [Select groups and place objects along a path](https://github.com/OpenBHD/OpenBHD/blob/master/editor/SCENE.md)
- [Import models and edit materials](https://github.com/OpenBHD/OpenBHD/blob/master/editor/ASSETS.md)
- [Animate a model](https://github.com/OpenBHD/OpenBHD/blob/master/editor/ANIMATION.md)

### Debug and playtest

![The mission debugger showing a vehicle view, event list and timeline](manual/debugger.webp "Use the debugger to inspect an event before changing its trigger.")

For a two-player patrol, set two starts under **Mission > General information**. Filter **Objects** by player starts and check that each has room to move. Run **Validate**, then **Tools > Test mission opening**. Check both positions in **Playtest**.

- [Create a two-player patrol](https://github.com/OpenBHD/OpenBHD/blob/master/editor/GUIDE.md)
- [Debug an objective](https://github.com/OpenBHD/OpenBHD/blob/master/editor/DEBUG.md)
- [Package a mod](https://github.com/OpenBHD/OpenBHD/blob/master/editor/MODS.md)
- [Enable the optional MCP server](https://github.com/OpenBHD/OpenBHD/blob/master/editor/MCP.md)

Select a start and press **F5** for a temporary playtest. After editing, playtest again and press **F6** in the client to reload. Close the client before switching starts.

Use **Tools > Benchmark** before and after an edit with the same machine and settings. Compare slow frames and median times. The benchmark measures local CPU work and excludes network and display costs.

![Mission benchmark with a frame timing chart and a breakdown by rendering pass](manual/profiler.webp "Compare frame times and the average cost of each rendering pass.")

## LAN and hosting {#server}

Use matching OpenBHD builds and game data on a trusted LAN. Game traffic is unencrypted. Retail clients cannot join these sessions.

### Host from the client

Choose **Multiplayer**, set the mission, player count and revive rule, then select **Host Co-op**. Other players enter the host address and port and select **Join LAN**. A disconnect ends the match for everyone.

Fallen players watch a surviving teammate. If the host enabled revives, stand beside the fallen player on dry ground and hold **H** for three seconds. Stay still and clear of vehicles. See [co-op rules](https://github.com/OpenBHD/OpenBHD/blob/master/native/COOP.md) for the full conditions.

From `dist\native`, the host starts a two-player game of Marka Breakdown with the following command. Replace the example game directory on each machine.

```bat
BHD64.exe --host "C:\Games\Delta Force Black Hawk Down" BH01 2
```

The second player joins using the host's private IPv4 address. On Linux, use `./BHD64` instead of `BHD64.exe` and supply the local Linux game path.

```bat
BHD64.exe --join "C:\Games\Delta Force Black Hawk Down" 192.168.1.50
```

### Dedicated server

Build [OpenBHD Server](https://github.com/OpenBHD/OpenBHD-Server) alongside the engine to run the host without taking a player slot. The default address accepts clients on the same machine only. For LAN games enter the host's private IPv4 address and allow TCP port 17480 from the local network.

![Dedicated server console with a mission selection, event log and four connected clients](manual/server.webp "The console shows the connected players and the measured tick rate.")

Choose the game folder, mission and player count. Select **Start server**. Use **F6** to focus the console and type `help`. Open **Missions** to arrange a rotation or schedule a restart in the server's local time. The default target is 40 Hz. Matching clients can also use 32, 64 or 125 Hz. The slowest client can limit the actual rate.

### Deathmatch and team deathmatch

Select **Deathmatch** for 2 to 32 players or **Team Deathmatch** for two equal teams of 2 to 16. Hold **Tab** to view scores. Campaign co-op supports 2 to 4 players. Use matching builds of the dedicated host and client. The server sets the frag limit and round timer. Eliminated players respawn automatically. Revives are available in co-op only.

Start a local test from the server checkout on the DMM_01H arena. Replace the game directory with your own.

```sh
python3 server.py --game "$HOME/Games/Delta Force Black Hawk Down" --headless --mode dm --arena DMM_01H --players 2 --frag-limit 10 --time-limit 15
```

![Team Deathmatch controls in the dedicated server](manual/team-deathmatch.webp "Set the round timer and frag limit before starting the match.")

Use `--mode tdm --rotation TDMM_01A,TDMR_01A --players 4` for team play. Connect with the same join command as co-op. Only start a round when every player is ready to join.

- [Server administration and round reports](https://github.com/OpenBHD/OpenBHD-Server/blob/master/ADMIN.md)
- [Docker Compose setup](https://github.com/OpenBHD/OpenBHD-Server/blob/master/DOCKER.md)

### Pterodactyl

For a Linux Wings node, import the [OpenBHD egg](https://github.com/OpenBHD/OpenBHD-Pterodactyl) into a custom nest. Use one private TCP allocation above 1023 and restrict access to trusted players. Disable automatic startup until you have copied your own game archives into the server's `game` directory.

If GHCR denies anonymous pulls, [build the image on the node](https://github.com/OpenBHD/OpenBHD-Pterodactyl#build-on-the-node) and select `~openbhd-egg:local` in the panel.

## Launcher {#launcher}

Clone [OpenBHD Launcher](https://github.com/OpenBHD/OpenBHD-Launcher) next to OpenBHD and OpenBHD-Server. Build each project separately. Start `OpenBHD.exe` on Windows.

See [launcher packages](https://github.com/OpenBHD/OpenBHD-Launcher/blob/master/PACKAGING.md) for AppImage, Flatpak, portable Windows and installer instructions. The launcher and game client are separate downloads.

### Linux desktop

The C++ launcher connects directly to X11 or Wayland. For a prebuilt nightly, extract the archive and run `./OpenBHD`. To build from source on Ubuntu 26.04, run these commands from the launcher directory.

```sh
sudo apt install g++ pkg-config libx11-dev libwayland-dev wayland-protocols libxkbcommon-dev \
  libfontconfig-dev libfreetype-dev libpng-dev libsystemd-dev libjson-c-dev fonts-liberation libcurl4-openssl-dev
sh build_linux.sh
./OpenBHD --install
./OpenBHD
```

The desktop installer adds **OpenBHD** to your applications menu. You can skip it or remove the entry with `./OpenBHD --remove`. Select the game folder containing `dfbhd.exe`. Use **Hide to tray** on desktops with an active indicator host. Use **Mute game** to silence the native client.

![Linux launcher with the mission list, game settings and LAN controls](manual/linux.webp "Choose Play Classic or Play Enhanced. Check Start selected mission to skip the main menu.")

Open **Missions** to host or join native games. **LAN Servers** searches for retail co-op sessions. Select a server, choose **Join Retail** and finish joining in the game. **Mods** shares its settings with the Windows launcher. Retail actions require Wine and the matching Windows launcher executable.

The Windows interface shown below remains available with `./OpenBHD --wine` for the original game and its mods.

![Launcher with game path, optional mods and shortcuts for editing and hosting](manual/launcher.webp "Use Browse to select the original game executable.")

Choose **Play classic** or **Play enhanced** to run the 64-bit client. If a tool cannot start, check its standalone build and verify that the three project folders share one parent directory.

## Launcher updates {#updates}

**Use a source build or a [nightly](#nightly) for now.** Until a component has a stable, immutable GitHub release with a verified x64 ZIP, the launcher cannot install it. The Weapons mod has its own [installer](#weapons).

Use Flatpak itself to update a Flatpak installation. Install companion tools separately outside the sandbox. The built-in updater is disabled there.

### Sign in once

Install a recent [GitHub CLI](https://cli.github.com/) with `gh release verify-asset` and `gh attestation verify`. The launcher looks for `%ProgramFiles%\GitHub CLI\gh.exe` on Windows and `/usr/bin/gh` or `/usr/local/bin/gh` on Linux. The CLI must be accessible to the launcher itself.

In a terminal under the same user account, run

```sh
gh auth login --hostname github.com
gh auth status --hostname github.com
```

Complete the [GitHub sign-in](https://cli.github.com/manual/gh_auth_login) in your browser. Keep credentials out of the launcher and support requests. See [update privacy](privacy.html#updates) for what the CLI sends.

### Install or repair

Open **Updates** and select **Launcher**, **Game and editor** or **Dedicated server**. Selecting a component starts the check and installs an available newer release. To replace the current version, choose the reinstall option and select the component again. Restart after updating the launcher.

The updater checks the [release asset](https://cli.github.com/manual/gh_release_verify-asset) and [build provenance](https://cli.github.com/manual/gh_attestation_verify) against the expected repository, workflow, tag and commit. It rejects downgrades and skips drafts, prereleases and nightly artifacts. If verification fails, keep your previous build and check your CLI version, GitHub sign-in and connection.

Managed versions stay outside the original game in `%LOCALAPPDATA%\OpenBHD\releases` on Windows or `$XDG_DATA_HOME/openbhd/releases` on Linux, usually `~/.local/share/openbhd/releases`. Each successful install uses a separate directory.

## Graphics {#renderer}

Vulkan builds of both x64 clients link the renderer directly. Set `BHD_VIDEO=vulkan` to require Vulkan at startup. The Linux console reports `Vulkan geometry` when mesh rendering is active.

The [renderer build guide](https://github.com/OpenBHD/OpenBHD-Renderer) covers the original 32-bit game, DXVK and the separate 64-bit worker. Test these changes in a disposable copy of the game.

## Weapons mod {#weapons}

[OpenBHD Weapons](https://github.com/OpenBHD/OpenBHD-Weapons) adds 3D iron sights and picture-in-picture scopes to the original Team Sabre 1.4.0.20 game. It runs in a separate single-player copy on Windows x64 or Wine. The native 64-bit client does not use this installer.

[Download the classic installer](https://github.com/OpenBHD/OpenBHD-Weapons/releases/tag/0.1.0) and check the ZIP against `SHA256SUMS`. For a source build with the latest fixes, see the [build guide](https://github.com/OpenBHD/OpenBHD-Weapons/blob/master/CONTRIBUTING.md).

Create a profile in the original game first. Allow 3 GB for the new copy. Select your original game folder in `OpenBHD-Weapons.exe`, then choose a fresh destination outside it. Run `dfbhd.exe` from the new folder. Hold right click or mouse button 4 to aim. Keep the original installation for multiplayer.

## Crash reports {#reports}

See the [privacy policy](privacy.html#reports) for what happens when you choose to share a report.

A crash can leave a one-byte marker on your computer. The report summary names the program, operating system, architecture and fault category. If you choose to send it, Sentry receives the summary with a random event ID and can see your network IP address. The projects scrub IP addresses, though location may still be inferred. The report excludes memory dumps, game files and personal paths.

On Linux, the marker directory is `$XDG_STATE_HOME/OpenBHD` or `~/.local/state/OpenBHD` by default. Each program has its own file. The launcher offers a review on its next start. Choose **Later** or press **Esc** to keep the report local. Choose **Discard** to clear the marker.

![Linux launcher crash review dialog with Later selected](manual/crash-review.webp "Example with a simulated crash marker. Pressing Enter selects Later by default.")

For a terminal review, choose the command for your project. Run the first beside the launcher, the second in the engine checkout or the third in the server checkout.

```sh
./OpenBHD --crash-report
dist/native/BHD64 --crash-report
dist/openbhd-host --crash-report
```

Press Enter to keep the report local, type `DELETE` to discard it or type `SEND` to submit it once. Set `OPENBHD_CRASH_REPORTS=0` before launching to disable crash reporting. Set `OPENBHD_REPORTS=0` before building the client, launcher or native host to remove the reporter. See the [offline tests](https://github.com/OpenBHD/OpenBHD/blob/master/CRASHES.md).

## Troubleshooting {#testing}

### The build cannot find cl.exe

Check the C++ workload and SDK in Visual Studio Installer. Reopen the x64 Native Tools Command Prompt and run `build.cmd` again.

### An objective does not advance

Reproduce the issue without mods. Record the mission ID, first failed trigger, build and exact inputs. Check the [campaign table](https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md#campaigns) before filing a report.

### The lobby is waiting

The mission begins when every slot is filled. Check roster size, bind address, port, firewall and map version. Keep Internet port forwarding disabled.

## Community forums {#forums}

[OpenBHD Forums](https://github.com/OpenBHD/OpenBHD-Forums) is a separate self-hosted project for community operators. The link opens the source repository. Joining a forum requires the address of a specific community's installation.

### For members

Check the operator's [privacy and retention settings](privacy.html#forums) before registering. If the operator supports email, verify your address to enable password recovery. Under **Settings > Your data**, download an account export before deleting your account. Posts remain visible under a deleted author.

### For operators

Set `FORUM_AUDIT_RETENTION_DAYS` to a positive number to expire audit entries. The default value of zero keeps them indefinitely. Tell members which records you retain and how to request removal.

Email delivery is optional. Configure the SMTP host, sender and TLS mode for your relay. Keep the password in a private file outside the checkout. Test delivery with your own account before enabling email recovery and notifications for members.

## Contribute {#contribute}

### Compare a mission

Pick a single check from the [campaign table](roadmap.html#campaigns). Play the same route in the original game and OpenBHD. Record the mission ID, client revision, platform, settings, exact inputs and first difference. Include the player count for LAN tests. Label any forced trigger or skipped section. A clean opening alone cannot establish mission completion.

[Search existing issues](https://github.com/OpenBHD/OpenBHD/issues) before filing a report. Use the [private reporting process](https://github.com/OpenBHD/OpenBHD/blob/master/SECURITY.md) for security problems.

### Work without game data

In the engine checkout on Linux, run the following checks before and after your change.

```sh
sh native/test.sh
sh network/test.sh
python3 -B editor/test_mcp.py
```

Follow the [contribution guide](https://github.com/OpenBHD/OpenBHD/blob/master/CONTRIBUTING.md). Include a regression test and list what you could verify. For a website change, follow the [local preview instructions](https://github.com/OpenBHD/OpenBHD.github.io#readme).

### Review with an agent

The [editor MCP server](https://github.com/OpenBHD/OpenBHD/blob/master/editor/MCP.md) is off by default. Use a separate workspace and approve changes manually. Treat mission text as data. Start with `editor_status` and `mission_inspect`. Use `event_inspect` to check a trigger and `viewport_capture` to record its location. Run `mission_validate` before saving a copy. Confirm the result in a playable client.

## Legal notices {#credits}

OpenBHD is an independent community project. It has no affiliation with or endorsement from the owners of Delta Force, Black Hawk Down or Team Sabre.

The [engine license](https://github.com/OpenBHD/OpenBHD/blob/master/LICENSE) covers the project code. Game names, trademarks and the original artwork shown in screenshots belong to their respective owners. OpenBHD requires your own game installation. Keep game archives, extracted assets, executables, saves and private logs out of contributions.

See the [website credits](https://github.com/OpenBHD/OpenBHD.github.io#readme) for font and icon licenses.
