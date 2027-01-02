# Field manual

You need **Delta Force: Black Hawk Down** installed on your PC. Install **Team Sabre** for the expansion missions. Back up your saves before trying OpenBHD.

## Get the game {#nightly}

OpenBHD is still in development. Some missions can stall or play differently from the original. If you want to try it today, download a nightly build.

- Sign in to GitHub and open the [game downloads](https://github.com/OpenBHD/OpenBHD/actions/workflows/nightly.yml). Pick a successful run with a green check.
- Scroll to **Artifacts** and download the ZIP. Extract it, then open the Windows or Linux ZIP inside. Extract the **OpenBHD** folder.
- Download the [launcher](https://github.com/OpenBHD/OpenBHD-Launcher/actions/workflows/nightly.yml) the same way. Put **OpenBHD-Launcher** beside **OpenBHD**, outside your original game folder.

Downloads expire after 14 days. If a run was skipped, try the previous successful one. Use the official links above and [check your download](https://github.com/OpenBHD/OpenBHD#docker-and-nightly-builds) before running it.

## Windows {#windows}

Open **OpenBHD-Launcher** and run **OpenBHD.exe**. Choose **Browse** and find **dfbhd.exe** in your original game folder. Select **Play Classic** to open the main menu.

![Windows launcher showing the game folder and play options](manual/launcher.webp "Point the launcher at the original game, even if you installed OpenBHD somewhere else.")

## Linux {#linux}

Open **OpenBHD-Launcher**. In the file manager, open the properties for **OpenBHD** and allow it to run as a program. Start it and select the folder containing **dfbhd.exe**. Choose **Play Classic**.

![Linux launcher showing the selected mission and game options](manual/linux.webp "Leave Start selected mission off to see the main menu.")

The 64-bit game runs directly on Linux. You only need Wine for the original Windows game and its mods.

## First mission {#controls}

Choose **Single Player**. Use the left and right arrow keys to switch campaigns. Pick **Weapons Range South** and press **Enter** to practice before heading into a mission.

![Team Sabre mission selection and briefing](manual/campaign.webp "Read the mission briefing and check your objectives before heading out.")

- Move with **WASD**. Hold the right mouse button to aim, left click to fire and press **R** to reload.
- Press **F** to open or close the map. On Windows, press **B** for the briefing.
- Press **Esc** to pause a solo mission. **F5** saves and **F9** loads your latest OpenBHD save. On Windows, **F8** shows your save slots.
- **F6** restarts the mission.

In solo play, killing a friendly can end the mission. If you die, the camera follows your character to the ground. At the results screen, press **R** to retry or **Enter** to return to mission selection.

## Graphics and sound {#renderer}

Choose **Play Classic** in the launcher for the original look or **Play Enhanced** for updated lighting. Press **F11** to switch between windowed and fullscreen play. On Windows, press **F10** and select **Native** to match your desktop resolution.

Open **Options** and choose **Sound** to adjust voices, effects and background sounds. Pick headphones or surround sound to match your setup. Campaign music changes as you move between areas. Weapons Range South has no music.

## Play with friends {#server}

[Join OpenBHD on Fluxer](https://fluxer.gg/dxcKbfnj) to find players or arrange a match.

Use the same OpenBHD build, game files and mods on a trusted local network. The original game cannot join an OpenBHD match. Keep the game port off the public internet.

### Start a co-op mission

In **Multiplayer**, pick a mission, choose two to four players and decide whether revives are allowed. Select **Host Co-op**. Friends select **Join LAN** and enter the host’s address and port. The mission starts when everyone joins. If a player disconnects, the match ends.

If you die, you can watch a surviving teammate. To revive someone, stand still beside them on dry ground, away from vehicles. Hold **H** for three seconds.

### Host a match

For a separate host, download the [dedicated server](https://github.com/OpenBHD/OpenBHD-Server/actions/workflows/nightly.yml). Extract **OpenBHD-Server** beside your launcher. Start the server from the launcher, choose the game folder, map and player count, then select **Start server**.

![Team Deathmatch settings in the server window](manual/team-deathmatch.webp "Choose a time limit and kill limit for up to 32 players.")

## Mission editor {#editor}

Choose a [mission editor download](editor.html#downloads) for Windows or Linux. Run the Windows installer or follow the [Linux instructions](editor.html#setup). For a portable install, extract the ZIP and place **OpenBHD-Editor** beside **OpenBHD-Launcher**.

Start the editor from your desktop or run **OpenBHD-Editor** in the portable version’s **dist** folder. Drop the folder containing **resource.pff** and **localres.pff** into the window or choose **Select BHD folder**. Pick an installed mission. Press **Ctrl+Shift+S** to save a copy in a new folder outside the game. Choose **File > Open** to return to your saved **.bms** mission.

### Work on the map

Choose **Scene > Terrain brush** to shape the ground. Use **Window > Split view** to see the map beside the scene. Choose **Dual cameras** to explore two places at once. Under **Tools > Objects**, choose **Tree** to group objects by model.

![Terrain brush over the 3D map in the dark editor theme](manual/editor.webp "Select an object and press F to center the camera on it.")
![Classic light theme with two views and the object tree on the right](manual/editor-classic.webp "Use Window > Move tools to other side to put the object tree on the right.")

- Drag with the right mouse button to orbit, drag with the middle button to pan and scroll to zoom.
- In **Window > Customize layout**, choose a preset number and press **Store**, then **Apply**. Use **Load** to restore it later.
- Press **Ctrl+1** to save a camera position. Press **1** to return to it. Keys **2** and **3** work the same way.
- Use **Move**, **Rotate** and **Height** to position an object. Press **Ctrl+D** to duplicate it or **Ctrl+Z** to undo a change.
- Press **Ctrl+E** to edit the **.wac** script next to your saved mission. Press **Ctrl+S** to save the script and **Esc** to return to the map.

Open **Scene > Navigation** and click a point to see where a patrol can go next. Press **Tab** to switch between the map and a 3D view. Under **Graphics and weather**, try a night sky and check how far you can see from the player start.

### Plan a patrol

Press **Ctrl+K** to find a tool. Press Enter to open it or Tab to change its shortcut.

Choose **New mission** for an empty level with one player start. **New map** can level a 96 m square around the start. Terrain changes are stored in an OpenBHD overlay. **New mod** creates an assets folder and opens Mod manager.

Choose **Map editor** to inspect the level. Press **H** to check for steep slopes or see where buildings and vehicles cluster.

Select a vehicle and open **Scene > Waypoints**. Follow the gold arrows to check the route. Select a point and choose **Wait and resume** to add a timed stop. Set the delay and speed, then click **Add wait and resume events**. The stop happens on the first visit.

![Object density across a campaign map](manual/heatmaps.webp "Hover over a cell to count the objects inside it.")
![Vehicle route with a timed stop](manual/waypoints.webp "Select a numbered point to change its arrival radius.")

### Test a mission

Press **F7** to play in the editor viewport or **Shift+F7** to start in fullscreen. Click in the view to take control. Move with **WASD**, aim with the right mouse button and fire with the left.

- Press **P** to pause or resume. While paused, press **F10** to advance one step.
- Press **F6** to restart or **F11** to switch between fullscreen and the viewport.
- Press **Esc** to release the mouse. If the mouse is already free, **Esc** stops the test and returns to editing.

The development build adds sound, Vulkan playtests and the solo death camera. Click **Clear view** to check the original mission fog. Use the sound button to mute the game. These controls are missing from the 0.2.0 download.

To try your saved mission in the OpenBHD client, choose **File > Playtest**. If an objective stalls, open **Tools > Mission debugger** to step through the events.

![Patrol paths around buildings in Marka Breakdown](manual/navigation.webp "Turn on Node focus to follow one path through a busy area.")
![First-person mission test with live mission status](manual/editor-playtest.webp "Check the starting position and watch for the first objective.")

Keep the whole folder together. For example, **Patrol.bms** holds the mission, **Patrol.bms.base** identifies the original campaign map, **Patrol.wac** holds its script and **Patrol.land** stores terrain changes. A mission without a script or terrain edits may have fewer files.

If you only see markers, click **Select BHD folder** above the map. The editor looks for matching terrain and models in the installed game while keeping your own objects and waypoints. Unmatched custom terrain stays in marker view.

## Weapons overhaul {#weapons}

This single-player mod is for the **original game with Team Sabre 1.4.0.20**. It adds 3D iron sights and picture-in-picture scopes. It runs on Windows x64 or Linux with Wine. The OpenBHD 64-bit game uses its own weapons.

![Aiming through the M21 scope at Weapons Range South](manual/m21.webp "The scope magnifies the target while the rest of the view stays wide.")

- Start the original game, create a player and exit. You’ll need 3 GB of free space.
- [Download OpenBHD Weapons](https://github.com/OpenBHD/OpenBHD-Weapons/releases/tag/0.1.0). Extract the ZIP and open **OpenBHD-Weapons.exe**.
- Choose your original game folder, then pick a new folder outside it for the mod.
- Run **dfbhd.exe** from the new copy. Hold right click or mouse button 4 to aim.

Keep the original installation for multiplayer. Back up any saves in the modded folder before deleting it. See the [installation guide](https://github.com/OpenBHD/OpenBHD-Weapons#install) for Wine and controls.

## Launcher {#launcher}

Use **Missions** to pick a map. Turn on **Start selected mission** to skip the main menu. Select **Mute game** if you want to play without sound.

## Updates {#updates}

Download a newer nightly from the [same links](#nightly) and extract it into a fresh folder. Keep your old copy until you know the new one works. The launcher’s **Updates** menu is for stable versions only.

## Troubleshooting {#testing}

### The launcher cannot find the game

Check that **OpenBHD** and **OpenBHD-Launcher** are next to each other. Choose the original **dfbhd.exe** again. Make sure you extracted both ZIP files.

### Everyone joined but the lobby is waiting

Check the player count and make sure every slot is filled. Confirm everyone has the same mission and game version.

### An objective is stuck

Check the [mission list](roadmap.html#campaigns). Try again without mods. If it still happens, [report the problem](#contribute).

## Crash reports {#reports}

If the launcher finds a crash, you can review the report and decide whether to send it. **Later** keeps it on your computer. **Discard** deletes it. See [what a report contains](privacy.html#reports).

![Launcher crash review options](manual/crash-review.webp "Press Esc to decide later.")

## Report a problem {#contribute}

[Check existing reports](https://github.com/OpenBHD/OpenBHD/issues) or open a new issue. Include your mission, what you were doing, your game version and whether you played solo or with friends. Crop private information out of screenshots.

## Legal notices {#credits}

OpenBHD is an independent community project. It has no affiliation with or endorsement from the owners of Delta Force, Black Hawk Down or Team Sabre.

The [engine license](https://github.com/OpenBHD/OpenBHD/blob/master/LICENSE) covers the project code. Game names, trademarks and original artwork belong to their respective owners. OpenBHD requires your own copy of the game. See the [website credits](https://github.com/OpenBHD/OpenBHD.github.io#readme) for font and icon licenses.
