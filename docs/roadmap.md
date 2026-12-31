# Roadmap

The reference is the 32-bit game with Team Sabre installed. Compare the default graphics and gameplay first. Keep visual upgrades optional until the reference runs are reproducible.

## Progress

| Check | Verified | Progress |
| --- | ---: | ---: |
| Maps loaded | 28 of 28 | 100.0% |
| Editor BMS and WAC round trips | 28 of 28 | 100.0% |
| Native LAN opening tests, 90 ticks with two, three and four players | 84 of 84 | 100.0% |
| Native co-op automated completions by roster size | 3 of 81 | 3.7% |
| Campaign Co-op start markers read | 109 of 109 | 100.0% |
| Opening checkpoints exchanged between Linux x64 and Windows x64 under Wine | 28 of 28 | 100.0% |
| BMS rules accepted | 2,730 of 3,197 | 85.4% |
| WAC blocks enabled | 1,376 of 1,397 | 98.5% |
| Campaign missions completed by the automated player | 1 of 27 | 3.7% |
| Full campaign missions verified against retail from start to finish | 0 of 27 | 0.0% |

Weapons Range South is a training map. The 27 campaign missions include 16 in Black Hawk Down and 11 in Team Sabre. Mogadishu Mile is the only unmodified campaign mission completed by the automated player. No overall parity percentage is available.

## Campaigns

BMS coverage measures the share of nonempty event rules accepted at load time. A rule can load and still wait forever for a missing actor or order. The WAC column counts disabled script blocks. Both figures are checked against the test log.

| ID | Mission | BMS accepted | BMS skipped | WAC disabled | Next check |
| --- | --- | ---: | ---: | ---: | --- |
| BH00 | Weapons Range South | 85.0% | 3 | 0 | Walk across each boundary and return before each warning. Check the save count after leaving. |
| BH01 | Marka Breakdown | 88.3% | 19 | 0 | Check event 115, the first casualty and event 35 in the ambush. |
| BH02 | Bandit's Crossing | 91.5% | 15 | 0 | Check group 59 after its last marker and the truck turn after tick 5592. |
| BH03 | River Raid | 59.2% | 60 | 1 | Trace each boat and passenger order through dismount and extraction. |
| BH04 | Gasoline Alley | 93.8% | 9 | 0 | Compare the Humvee ambush, vehicle damage and squad regrouping. |
| BH06 | Besieged | 87.2% | 15 | 0 | Survive the opening ride with normal enemy sight. Record civilian losses. |
| BH08 | Radio Aidid | 100.0% | 0 | 0 | Follow the generator objective through the final win and loss branches. |
| BH10 | Russian Underground | 86.3% | 20 | 7 | Resolve the seven disabled script blocks and follow the door gun transfer. |
| BH11 | Shattered Palace | 87.2% | 17 | 1 | Trace the first missing event dependency and confirm squad arrival times. |
| BH13 | Diplomatic Immunity | 80.2% | 20 | 3 | Check the escort turn at tick 2538, the player death at 59 seconds and embassy pickups. |
| BH14 | Shore Patrol | 83.0% | 28 | 0 | Compare the minefield directive, mortar impacts and follow-up triggers. |
| BH15 | Irene | 80.4% | 19 | 2 | Check the initial airfield orders and both disabled script branches. |
| BH16 | Lost Convoy | 87.8% | 16 | 1 | Record a complete convoy route with a disabled vehicle. |
| BH17 | Valiant Soldiers | 89.8% | 13 | 1 | Play through the four rescues with combat and compare the extraction at event 114. |
| BH18 | Last Stand | 99.4% | 1 | 0 | Destroy both mortars and extract with normal combat and no repositioning. |
| BH19 | Mogadishu Mile | 100.0% | 0 | 0 | Repeat the automated finish manually. Compare squad survival and scoring. |
| BH20 | Aidid Takedown | 88.6% | 8 | 1 | Verify the truck exit, alley approach and final extraction orders. |
| TS01 | Drug Smuggling Harbor | 89.4% | 7 | 0 | Compare the helicopter turns and landing after tick 1328. |
| TS02 | Jungle Airfield Takedown | 81.2% | 19 | 0 | Clear the camp on foot and destroy both radios without moving the player by script. |
| TS03 | Jungle Raid | 41.5% | 31 | 2 | Resolve both WAC blocks and compare jungle movement and visibility. |
| TS04 | Attempted Arrest | 89.7% | 7 | 0 | Follow the target vehicle, verify arrest conditions and test escape. |
| TS05 | Island Villa Assault | 73.5% | 13 | 2 | Check the landing order, release from the minigun and rear ramp exit. |
| TS06 | Kharq Island Infiltration | 91.5% | 13 | 0 | Follow the squad into the water and board the RHIB without assistance. |
| TS07 | Kharq Island Oil Terminal | 67.5% | 40 | 0 | Trace the first rejected orders and check the terminal approach. |
| TS08 | Doroud Oil Drilling Platform | 85.5% | 19 | 0 | Destroy all launchers and depart without disabling enemy sight. |
| TS09 | Coastal Pipeline Pump Station | 83.7% | 16 | 0 | Check pump station objective order, demolition and retreat. |
| TS10 | Gachsaran Oil Field | 87.9% | 16 | 0 | Compare convoy speeds and waypoint visits through the last stop. |
| TS11 | Rebel Mountain Stronghold | 73.3% | 23 | 0 | Check the gunship route, targeting and final stronghold objectives. |
