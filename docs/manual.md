# Field manual

Install **Delta Force: Black Hawk Down** first. Install **Team Sabre** for the expansion missions. Keep your source folders outside the game directory and back up your saves. Both campaigns are in development.

## Build on Windows {#windows}

Install Git and Python 3.13 with the Python launcher. In Visual Studio Installer, choose **Desktop development with C++** and include the Windows SDK. Open the **x64 Native Tools Command Prompt** in your projects folder.

```bat
git clone https://github.com/OpenBHD/OpenBHD.git
cd OpenBHD
py -3 -m pip install Pillow
build.cmd
dist\native\BHD64.exe
```

Select the original `dfbhd.exe` when prompted. For enhanced graphics, close the client and run `dist\native\Enhanced.cmd`.

## Run on Linux {#linux}

On x86-64 Ubuntu 24.04, build the Windows client with MinGW and start it with Wine.

```sh
sudo apt install git g++ make g++-mingw-w64-x86-64-posix python3-pil python3-tk wine wine64
git clone https://github.com/OpenBHD/OpenBHD.git
cd OpenBHD
MINGW_CXX=x86_64-w64-mingw32-g++-posix sh native/build.sh
wine dist/native/BHD64.exe
```

Select the original `dfbhd.exe`. Keep the same Wine prefix when returning to a save. For enhanced graphics run `sh dist/native/enhanced.sh`.

## First mission {#controls}

Start on Weapons Range South to check movement and aiming. Campaign missions open on the map. Press **F** to enter first person and **B** to read the briefing.

- Move with **WASD**. Hold the right mouse button to aim. Left click to fire and press **R** to reload.
- Use **G** at a mounted gun. Press **E** to leave a vehicle when safe.
- Press **F10** for resolution, night vision and mouse settings. Choose **Native** for desktop resolution. Press **F11** to toggle borderless mode.
- In solo play, **F5** saves, **F8** opens the mission slots and **F9** loads the latest native save. **F6** restarts the mission.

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

The second player joins using the host's private IPv4 address. On Linux, prefix each command with `wine`.

```bat
BHD64.exe --join "C:\Games\Delta Force Black Hawk Down" 192.168.1.50
```

### Dedicated server

Build [OpenBHD Server](https://github.com/OpenBHD/OpenBHD-Server) alongside the engine to run the host without taking a player slot. The default address accepts clients on the same machine only. For LAN games enter the host's private IPv4 address and allow TCP port 17480 from the local network.

![Dedicated server console with a mission selection, event log and four connected clients](manual/server.webp "The console shows the connected players and the measured tick rate.")

Choose the game folder, mission and player count. Select **Start server**. Use **F6** to focus the console and type `help`. Open **Missions** to arrange a rotation or schedule a restart in the server's local time. The default target is 40 Hz. Matching clients can also use 32, 64 or 125 Hz. The slowest client can limit the actual rate.

### Deathmatch and team deathmatch

Select **Deathmatch** for two to four players or **Team Deathmatch** for two teams of two. Use matching builds of the dedicated host and client. The server sets the frag limit and round timer. Eliminated players respawn automatically. Revives are available in co-op only.

Start a local test from the server checkout with Weapons Range South. Replace the game directory with your own.

```sh
python3 server.py --game "$HOME/Games/Delta Force Black Hawk Down" --headless --mode dm --mission BH00 --players 2 --frag-limit 10 --time-limit 15
```

Use `--mode tdm --players 4` for team play. Connect with the same join command as co-op. Only start a round when every player is ready to join.

- [Server administration and round reports](https://github.com/OpenBHD/OpenBHD-Server/blob/master/ADMIN.md)
- [Docker Compose setup](https://github.com/OpenBHD/OpenBHD-Server/blob/master/DOCKER.md)

## Launcher {#launcher}

Clone [OpenBHD Launcher](https://github.com/OpenBHD/OpenBHD-Launcher) next to OpenBHD and OpenBHD-Server. Build each project separately. Start `OpenBHD.exe` on Windows or run `python3 launch.py` on Linux.

![Launcher with game path, optional mods and shortcuts for editing and hosting](manual/launcher.webp "Use Browse to select the original game executable.")

Choose **Play classic** or **Play enhanced** to run the 64-bit client. If a tool cannot start, check its standalone build and verify that the three project folders share one parent directory.

## Vulkan renderer {#renderer}

The [renderer build guide](https://github.com/OpenBHD/OpenBHD-Renderer) covers the original 32-bit game, DXVK and the separate 64-bit worker. Test these changes in a disposable copy of the game.

## Troubleshooting {#testing}

### The build cannot find cl.exe

Check the C++ workload and SDK in Visual Studio Installer. Reopen the x64 Native Tools Command Prompt and run `build.cmd` again.

### An objective does not advance

Reproduce the issue without mods. Record the mission ID, first failed trigger, build and exact inputs. Check the [campaign table](https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md#campaigns) before filing a report.

### The lobby is waiting

The mission begins when every slot is filled. Check roster size, bind address, port, firewall and map version. Keep Internet port forwarding disabled.
