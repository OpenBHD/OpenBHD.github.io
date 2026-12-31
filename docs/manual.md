# Field manual

Install **Delta Force: Black Hawk Down** first. Install **Team Sabre** for the expansion missions. Keep your source folders outside the game directory and back up your saves. Both campaigns are in development.

## Nightly builds {#nightly}

Nightly artifacts are experimental. There are no stable release binaries yet.

Sign in to GitHub and open the latest run with a successful **build** job in the project you need. Download its artifact and extract the outer ZIP. Each download includes SHA256SUMS. On Linux, run `sha256sum -c SHA256SUMS` from the extracted folder. On Windows, use `Get-FileHash` in PowerShell and compare the SHA256 value.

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
sudo apt install git g++ make pkg-config python3-pil libsdl3-dev glslang-tools
git clone https://github.com/OpenBHD/OpenBHD.git
git clone https://github.com/OpenBHD/OpenBHD-Renderer.git
cd OpenBHD
BHD_VULKAN=1 sh native/build_linux.sh
dist/native/BHD64 --enhanced "$HOME/Games/Delta Force Black Hawk Down" BH13
```

Replace the example path with your game folder. The x64 client runs directly on Wayland and X11. Use **F** for the map, **F5** to save, **F9** to load and **F11** for fullscreen. The Windows settings and save browser are still separate.

Both clients keep the scene on the GPU through lighting, reflections, particles, night vision and weapon optics. The CPU prepares visible geometry, terrain samples, wave data and HUD artwork. The native client runs without the Windows bridge.

Set `BHD_MESHES=cpu` to compare software geometry with the same Vulkan display. On older GPUs, set `BHD_VIDEO=opengl` for OpenGL 2.1 presentation and filtering with CPU scene rendering. Use `BHD_VIDEO=software` for software display. For a software build, skip the renderer checkout and run `BHD_VULKAN=0 sh native/build_linux.sh`. Set `BHD_MUTE=1` to silence game audio.

## First mission {#controls}

Leave the mission code out to open the main menu. Under **Single Player**, use Left and Right to switch campaigns and Enter to play. Start on Weapons Range South to check movement and aiming. Press **Esc** to pause solo play. Under **Options**, choose **Sound** to adjust voice, effects and ambience or switch to headphones or surround sound.

On Windows, campaign missions started directly from the command line open on the map. Press **F** to enter first person and **B** to read the briefing.

- Move with **WASD**. Hold the right mouse button to aim. Left click to fire and press **R** to reload.
- Use **G** at a mounted gun. Press **E** to leave a vehicle when safe.
- On Windows, press **F10** for resolution, night vision and mouse settings. Choose **Native** for desktop resolution. Press **F11** to toggle borderless mode.
- In solo play, **F5** saves, **F8** on Windows opens the mission slots and **F9** loads the latest native save. **F6** restarts the mission.

[All controls and save behaviour](https://github.com/OpenBHD/OpenBHD/blob/master/native/README.md)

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

![The mission debugger showing a vehicle view, event list and timeline](manual/debugger.webp "Use the debugger to inspect an event before changing its trigger.")

For a two-player patrol, set two starts under **Mission > General information**. Filter **Objects** by player starts and check that each has room to move. Run **Validate**, then **Tools > Test mission opening**. Check both positions in **Playtest**.

- [Create a two-player patrol](https://github.com/OpenBHD/OpenBHD/blob/master/editor/GUIDE.md)
- [Debug an objective](https://github.com/OpenBHD/OpenBHD/blob/master/editor/DEBUG.md)
- [Package a mod](https://github.com/OpenBHD/OpenBHD/blob/master/editor/MODS.md)
- [Enable the optional MCP server](https://github.com/OpenBHD/OpenBHD/blob/master/editor/MCP.md)

## LAN and hosting {#server}

Use matching OpenBHD builds and game data on a trusted LAN. Game traffic is unencrypted. Retail clients cannot join these sessions.

### Host from the client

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

## Launcher {#launcher}

Clone [OpenBHD Launcher](https://github.com/OpenBHD/OpenBHD-Launcher) next to OpenBHD and OpenBHD-Server. Build each project separately. Start `OpenBHD.exe` on Windows.

See [launcher packages](https://github.com/OpenBHD/OpenBHD-Launcher/blob/master/PACKAGING.md) for AppImage, Flatpak, portable Windows and installer instructions. The launcher and game client are separate downloads.

### Linux desktop

The C++ launcher connects directly to X11 or Wayland. For a prebuilt nightly, extract the archive and run `./OpenBHD`. To build from source on Ubuntu 26.04, run these commands from the launcher directory.

```sh
sudo apt install g++ pkg-config libx11-dev libwayland-dev wayland-protocols libxkbcommon-dev \
  libfontconfig-dev libfreetype-dev libpng-dev libsystemd-dev libjson-c-dev fonts-liberation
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

## Vulkan renderer {#renderer}

Both x64 clients link the renderer directly. Set `BHD_VIDEO=vulkan` to require Vulkan at startup. The Linux console reports `Vulkan geometry` when mesh rendering is active.

The [renderer build guide](https://github.com/OpenBHD/OpenBHD-Renderer) covers the original 32-bit game, DXVK and the separate 64-bit worker. Test these changes in a disposable copy of the game.

## Troubleshooting {#testing}

### The build cannot find cl.exe

Check the C++ workload and SDK in Visual Studio Installer. Reopen the x64 Native Tools Command Prompt and run `build.cmd` again.

### An objective does not advance

Reproduce the issue without mods. Record the mission ID, first failed trigger, build and exact inputs. Check the [campaign table](https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md#campaigns) before filing a report.

### The lobby is waiting

The mission begins when every slot is filled. Check roster size, bind address, port, firewall and map version. Keep Internet port forwarding disabled.
