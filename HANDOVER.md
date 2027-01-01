# The Broken Thrones: handover notes

Read this first if you are picking the project up in a new Claude account or a new chat.
State as of 1 January 2027, build 143. Newest facts are under the build headings and in the Play Store plan; where an older note disagrees, the newer one wins.

## What the game is

A Total War style medieval strategy game for Android: campaign map, real-time battles and sieges with about 300 men, a story told in painted scenes, dilemmas, and diplomacy. The player is Caelan, the young king of Arden, fighting his three brothers (Osric, Bran, Varen) and later the Iron Mask of Ormana. Other nations: Terfein, Odei, Trevelle, Yova, Vaskar.

## Where everything lives

- GitHub repo: https://github.com/greatGI-ART/BROKEN-THRONES (GitHub account: greatGI-ART). The repo is the only home of the game. Chats and Claude accounts are not.
- `www/game.html`: the whole game in one file (all code, story and logic).
- `www/art/`: paintings as .webp. They are listed in `INTROIMG` inside game.html, and `ARTB` records the build in which each painting last changed, so phones download only new paintings.
- `www/music/`: 32 music tracks.
- `www/index.html`: the phone loader. It checks `www/version.json` for updates and downloads the new game.html.
- `www/version.json`: the current build number and the update notes that players see.
- `android/`: the Capacitor Android project. Signing key: `android/app/brokenthrones.keystore` (store and key password `android`, alias `androiddebugkey`). Keep this key: phones only accept updates signed with it.
- `art-ref/references/`: reference pictures for faces, clothes, flags and style. Attach the right ones to every new picture prompt so characters stay the same. `Five kingdom flags` shows each flag.
- `store/`: the Google Play page. Text, privacy policy and form answers are in `store/STORE-PAGE.md`, with the icon, banner and screenshots.
- `tools/tests/`: test scripts (Playwright and Chrome). Their paths point at `/home/claude`, so change them first. `t64.py` plays Part 1, `tp2.py` Part 2, `ts.py` checks old saves (it needs an older game file as `srv/old.html`), `hp4.py` checks that every picture shows offline, `v107.py` tests a bad network, `v106.py` tests the lock. `addart.py` adds a painting.
- `tools/release.sh`: copies a new game.html in and bumps the build number.
- `tools/check.py`: pulls the scripts out of game.html into /tmp/all.js so they can be syntax-checked.
- `.github/workflows/build.yml`: builds the APK on every push and puts it on the release tagged `latest` as `TheBrokenThrones.apk`.
- `.github/workflows/pages.yml`: the laptop (web) version. It now runs by hand only. The web version is frozen at build 70.

## How phone updates work (important)

The app downloads updates from `raw.githubusercontent.com/greatGI-ART/BROKEN-THRONES/main/www/`. If the repo is made private, phone updates stop working. Before making it private, the update source must move somewhere else, or the Play Store must take over updates.

## How to release a new build

1. Edit game.html.
2. `python3 tools/check.py game.html && node --check /tmp/all.js`
3. `bash tools/release.sh /path/to/game.html "What changed"`
4. Commit `www/` (and any android changes) and push to `main`.
5. Wait for the build workflow, then download `TheBrokenThrones.apk` from the `latest` release and send it to the owner.

Rules: saved games must always survive an update (add migrations for old saves). Bundle the approved changes into one release rather than many small ones.

## The owner's rules

- Build only what the owner has approved.
- No em dashes. Keep explanations short and plain.
- No underscores in file names given for download.
- Never type the owner's passwords. They sign into ChatGPT, Gemini and GitHub themselves.
- Don't script or automate ChatGPT (it breaks OpenAI's terms). The owner makes pictures from prompts Claude writes.
- If Claude gets something wrong, apologise plainly.
- New pictures: ChatGPT first, then Gemini redraws them. Claude may attach the references and type the prompt in the browser, but the owner presses send, one picture at a time. Compare every Gemini picture with its original before adding it.
- Ask before downloading anything in the owner's browser.
- No in-battle decisions, no sellswords, no town guard for empty cities.

## Decisions already made

- Selling: Part 1 is free. Part 2 is a one-time unlock ($2), with no ads. See Build 104 for where the lock comes.
- No sellswords. Corvin's outlaw band exists as a story army only.
- All in-battle decisions are removed. Archers carry 45 arrows (build 113, was 35). Ormana lands in three waves.
- King's business panel (11 matters) is on the campaign map.
- Peaceful-king ending and the secret chronicle are in; the five other extra story moments were scrapped.
- The weeping statue dilemma is removed (owner felt it could offend Catholics).
- War record: deaths and prisoners after each campaign battle, totals under Menu > War record and in the chronicle.
- Music: final siege scenes use k_demon, the ending uses k_lament throughout, and everything else keeps its default.
- Arden soldiers: plain red surcoats, no emblem, open-faced helmets. Arden's banner: two crossed white spears on red.

- Build 80: every kingdom fights Ormana; a kingdom merely at peace helps Arden only against Ormana; only sworn allies join other wars.
- Build 81: kingdoms go to war with each other before Ormana lands (natQuarrel, natFight), and the One Banner mission unites them (bannerDlg, bnJoin). Paintings `council` and `onebanner` still use stand-ins through SCALIAS until the owner makes them.
- `www/index.html` must always be the small loader (tools/loader.html); release.sh copies it in.

- Rain has its effect again (build 113, the owner asked for it back): hits x0.6, range x0.85, speed x0.85.
- Osric is fat, fair and untrained. He never fights: his champion, Sir Aldric Vane, leads his men and makes the last stand (build 83).
- City defence battles (build 83): when an enemy storms a walled city Arden holds, Arden fights from inside (`CB.defend`, `SG.def===0`, `aiAssault`, `initDefence`). STORM and `stormCh` decide who storms and when; Osric and Trevelle prefer to starve you out, Ormana almost always storms.
- Arrows hit charging horsemen about 1 time in 10 (build 83). Nothing else about archers changed.

- Kingdoms in danger (build 84): `helpTurn`, `danger`, `callEv`, `recallEv`. A kingdom about to be overrun calls on Caelan through King's business and offers silver or land it really has; Yova offers Maren's hand against Ormana. Promises live in `CS.p2.plg` (four seasons). Council kingdoms call their soldiers home instead and send survivors back when safe (`CS.p2.rec`).
- Friendly roads: `guest(k)` lets Arden march through sworn, promised and saved kingdoms without war.
- Allied units fight in their own colours (`banOf`, `sprU`, `teamS`).
- All the pictures for kingdoms in danger, the last stand and the endings are in (build 89). `onebanner` shows the coronation painting on purpose, because any picture that counts kingdoms is wrong once one is defeated.

- Surrender (build 85): accepting gives Honour +2, refusing gives Dread +4 and Honour -2.
- Thorne: lean, clean-shaven, grey-blond (build 88). te_mask stays as it is.

- One colour look (build 87): 77 paintings were matched to the Iron Mask close-ups and the ship's hold with `tools/grade.py`. Run `grade()` once on every new painting before adding it, and never twice on the same file. The brighter originals are in git history before build 87.

- Build 89: `cDisband` (send a unit home, no refund; guard and allied soldiers excluded) and `lentHome` (send the Trevelle highlanders back: +10 goodwill, kept in `CS.trvHome`, they join Trevelle's army if war comes).
- Sacking (build 89): `ormSack` runs inside cSave and compares the map with `CS.p2.osk`; every town Ormana takes is sacked for 4 seasons. `isSk(pid)` stops all recruiting and refilling there, for everyone. `CS.p2.oskN` lists sacked towns, and the Iron Mask names them in the ending (`oskNames`).
- Both councils (the coalition and One Banner) are announced by a herald in the square, never shown.
- Osric has his own last stand (`fs_stand_o`) and pardon (`pardon_o`) paintings; Bran and Varen use `fs_stand` and `pardon`.
- When Caelan escapes, the ending stops at the Iron Mask laughing (owner's choice). Holm gets no new pictures.

- Statistics page (build 90, Menu > Statistics, replaces War record): `warShow`. Battles and dead are in `CS.war`; everything else is in `CS.st` (`stS`, `stRec`, `stMap`, `stBattle`, `stDesert`). Older saves start counting from the season they update.

- Dread raises recruiting prices (build 91): +25% at Dread 50, +50% at Dread 75 (`dreadUp`, `costOf`). Player only; season pay is unchanged.

- New campaign map (build 92): earth-brown 3D land, borders in the owner's colour, a square flag over every castle (it shows who owns the town), and one 3D figure for every unit in an army, up to ten. Neighbour nations fly their flag over their name in Part 1. The owner chose brown over green so Trevelle's flag stands out, and rejected single large commanders per army.
- Map code: `landPic` (land, coast), `cRender` (borders), `squad`/`fig`/`drawSquad` (figures, dyed at run time from one grey set), `cityFlag`, `armyFlag`, `campSpot` (where armies camp), `MCOL` (map colours). Pictures are in `MAPART` inside game.html. They were made in Blender with the scripts in `tools/map3d` (MakeHuman CC0 base for heads; everything else is our own).

- Snow in Terfein (build 93): sieges take snow from the city's region (`SIEGEREG`, `landR()`, `isCold()`), roofs carry snow, and Ormana battles in Terfein are fought on snow instead of the beach. Karrow and Northreach (Vaskar) fight in woodland, to match the map. Build 94: every siege uses its own region's ground (steppe, rock and heath, leafy woodland, sand and grass), Ormana battles are fought on the land where they happen instead of always on a beach, and Eastbrook fights on Odei's steppe.

- Movement hints (build 95): the owner chose moving chevrons with a marker on each town (`moveMarks`, `hChev`, `hMark`): red = an enemy army waits, gold = no army there, white = his own town.
- City sieges (build 96): every walled city has its own plan in `CITY` (convex rings of walls from the outside in, `mkRing`). Three walls for Maskhold, a keep for Aurenhall and Aldmoor, a double wall for Hollin, one wall for Varda (round), Farwood and Yovard. Only four shapes are allowed (owner's choice, build 97): round (Varda, Hollin), square (Yovard), hexagonal (Aldmoor, Farwood) and rectangular (Aurenhall, Maskhold). Inner walls only where a city's importance calls for it.
- Siege rules (build 96): rams go in through a broken gate to the next one, and men carry ladders to any wall (`siegeOrder`). A tower shoots only while its side has men on that wall beside it (`t.man`). The enemy falls back wall by wall (`SG.cur` in `aiSiege`), and storms the same way (`aiAssault`). All paths use one way-finder (`routeSiege`). Reset `SG.tg` whenever a gate or wall breaks.
- The last brother's siege uses `CB.phase`: 1 the outer wall, 2 the keep from inside the city, 3 the yard of the keep.
- Maskhold holds an army of about 100 men (`MASKHOLD`), topped up once in older saves (`maskArmy`). The owner does not want a cutscene for it.

## Build 98
- Story paintings newer than the installed app used to be given up on after 4 seconds on a slow line, leaving a scene with no picture. `artFetch()` now fetches them after an update and keeps them on the phone (IndexedDB `tbt_art`); `scImg` uses the kept copy first and retries online last.
- "N is saved" no longer speaks of a siege. The painting `saved` still shows ladders: a cleaned version is to come.

## Build 99
- Farmland back on the 3D map: `tools/map3d/farms.py` paints patchwork fields on open flat ground of the finished land picture (none on snow).
- `dl_well` is the ChatGPT painting again (Gemini had drawn a different scene).
- Title screen shows "Getting pictures: n of m" while new paintings are fetched, then "All pictures saved" by the version. A scene now waits up to 8 s for its painting.

## Build 100
- `holmRise()`: with no coalition by 8 seasons before Ormana lands (until 3 before), Holm turns on his own: with pardoned brothers, else with an exiled one, else alone (owner `rebels`, army `q:'holm'`, which does march). Sets `P.holm`, so Thorne becomes the adviser. `P.holmR` stops a later coalition repeating it.
- A kingdom's plea opens as soon as the envoy arrives (still "Decide later"). `plea_<nation>` is used whenever that painting exists; Yova always uses `plea_yova`.

## Build 101
- **The twist:** Caelan is a usurper. Halvard's lips moved but no words came; Holm was paid to say "Caelan is king". Opening rewritten (Holm speaks first, Caelan stays silent), quiet clues in Holm's letters and last words, and the truth in `seerEnd()`. Never state it plainly before the end.
- Caelan's great-grandfather drove Ormana over the sea and was the last High King. Halvard ruled Arden only.
- `trevMe()`: who started the war with Trevelle (`P.trS`); Aldous's speeches, capture and fate lines follow it.
- `ormFallen()`/`ORMDEATH`: a kingdom that falls to Ormana has its own scenes. `P.seatBy` remembers who took each capital. If Yova falls, `P.wed` ends.
- Grain gifts and tribute: once a season for each kingdom (`gwSent`).
- Sworn kingdoms raise nothing new: `bnHand()` puts their existing armies under Caelan; only the royal guard stays home. They go home if their land is in danger, and when they leave the banner.
- Betrothal to Maren: Yova's army and half of Yova's taxes (`wedInc`).
- New `blacksails` painting.

## Build 102
- Caelan can marry High Chief Yrsa of Vaskar instead of Maren, never both (`wedTo()`, `P.wedV`). She accepts after Vaskar is saved, or after 3 battles won (against Vaskar if at war, else Ormana, Terfein or Odei). Gives Vaskar's army and half its taxes. She is loyal: kills the assassin, then holds the door (`CS.endY` = 'door' or 'queen', also in the legacy save).

## Build 103
- Nine paintings: `saved` (no siege in it now), `plea_vaskar`, `plea_terfein`, `plea_odei`, `yrsa_door`, `betroth_y`, `wed_yrsa`, `onebanner`, `kingstatue`.
- Ormana lands four armies in every wave (12 in all, was 7). `ormCoast(n,first)` picks the landing places: the coast first, then open country next to it, never a walled town inland.
- High King scene has three pages: the kneeling kings, the statue, and the refugees made to build it (the owner's idea). The line about Ormana shows only once Ormana has landed.
- The owner does not want a town guard for empty walled cities.

## Build 104
- Pictures missing on the phone: one stuck download used to block every painting after it, for good. `picGet()` gives up after 25 s and moves on; `artFetch()` never stops while something is missing and restarts when the internet comes back; `picSwap()` puts a painting into a scene the moment it arrives; a painting that failed is tried again after 4 s.
- Menu > Pictures (`picCheck`) opens every painting and names any that are missing. Ask the owner for that screen first when a picture does not show.
- The secret chronicle and "To be continued" now use `theend`.
- Trevelle strikes after 8 seasons of Part 2 (was 12).
- The lock for Part 2 (`PAYON`, off): comes when Trevelle strikes, when Caelan has conquered two kingdoms, or 4 seasons after he attacks Trevelle (`payDue`). `window.TBTPAY={price,buy(),restore()}` is the bridge the Google Play plugin must provide. Price: $2, one payment.

## Build 105
- `feast` redrawn so Holm looks like himself. Holm: about sixty, short cropped white-grey hair, no beard, lean bony face, scar on the forehead, dark red cloak. Guide: `art-ref/references/Marshal Holm face.jpg`.

## Build 106
- Holm redrawn to match his other pictures in `pardon`, `pardon_o` and `dl_confession` (short white-grey hair, no beard). His face in the confession was also darkened to suit the firelight.

## Build 107 (sieges put right)
- Placing: every unit starts on open ground (`clearBlock`, `standClear`), never in a house. A unit sent to a house stops on the nearest open ground. Several units sent to a wall spread along it.
- A man's place in the line is never across a wall or inside a house from his unit (`inReach`). This was the "invisible obstacle".
- Walls: `upOn(t)` tells which wall a unit is on, even while it is still climbing (before this, men ordered at a climbing enemy were dropped outside). They fight three abreast, no flank bonus up there, and idle foot meet an enemy who comes up near them. Gates and breaches cut the walkway (`wallGaps`, `wallArc`, `wallWalk` returns null when cut).
- Men climb and come down over a moment (`glide`, `m.gl`) instead of jumping. Defenders always come down inside.
- A breach kills about four in ten of the men on that stretch, not all of them.
- Defenders go in and out by their own gate (sally); the attackers turn on men who come out.
- Broken defenders run to the heart of the city (`siegeRout`), attackers to their camp. Disengage inside a city also pulls back towards the heart.
- Tests: `inv.py` (random orders in all cities, looks for men in houses, off the wall or stuck), `scen.py` (sally, every breach, wall fight), `bal.py` (difficulty), all in `tools/tests/`.

## Build 108
- A tap on the rubble of a breach or a fallen gate means the gap (`gapAt`), never the wall or tower beside it. Several units sent there line up behind the first. Defenders go out and in through any breach, tested in all cities (`gap.py`).
- Broken defenders: the owner chose the rule built in 109.

## Build 109
- Walls stop arrows (`clearShot`, `seesUnit`, `shotsAt`): men on the ground behind a standing wall or shut gate cannot be shot from the other side, both ways. A breach or fallen gate opens the view. Men on a wall see over their own wall. Battlements: shots from outside hit men on the wall 70% less, no cover from inside. Bowmen in the street ordered at men outside go up on the wall. Towers weakened (damage 2, reach 42) to keep storms possible (`bal.py`).
- Broken defenders run to the heart of the city; if it is lost (`heartLost`) or the way is blocked they escape by the nearest gate or gap (`escapeWay`, `u.flo`) and off the map. Enemy horse chase them.
- Campaign: an army in a besieged city can only attack its besieger (`shutIn`, `shutAsk`); nobody marches or merges in or out, no reinforcement elsewhere, no retreat when stormed out of a siege. Same for enemy armies.
- Maskhold always starts a siege with food for ten seasons (`cityGr`).
- The Start battle bar is closed by `endGame`. River bends, lakes and rocks in field battles are walked round (`route` falls back to the grid way-finder). No more "Infinity seasons". A kingdom at war with Arden leaves Arden's towns (`guestLeaves`). Trevelle's loaned company never arrives on top of an enemy.
- Tests: `sweep.py` (fast campaigns, reads every message), `field.py`, `n109.py`, `c109.py`, `dep.py`.
- Peace with Trevelle before the coalition: the owner decided AGAINST it. After the betrayal neither side can trust the other. Keep it hidden in Diplomacy until the coalition.

## Build 110
- The campaign guide (`GUIDE`) must not spoil the story (owner's rule). Pages on the One Banner and on kingdoms in danger are gone: the advisor's One Banner scene (`P.bnA`) and the envoys explain them when they happen. Do not name Ormana, the Seer, the coalition or the One Banner in the guide.

## Build 111
- Nothing gets into a surrounded city: no recruits, no recovery, no new army, for either side (`shutIn`, `isBesieged`).
- Horse archers are not Arden's (owner's rule): gone from Arden's recruiting and from Bran. Odei has them; Ormana has its own Steppe archers. Units already in a save stay.
- Two of Arden's armies in one province fight together and leave together (`leaveWith`). Before this the second stayed in the lost province with the enemy.
- Units of their own for each land: approved, built in 112.

## Build 112 (units by land, elites, map soldiers)
- `LANDU`: Pikemen (Trevelle), Axemen (Terfein, Vaskar), Javelins (Yova, Vaskar), Horse archers (Odei). Arden can raise them only while standing in that land (`canRaise`). The brothers and Holm are Arden men and no longer have them.
- `ELITE`: Huskarls (Terfein), Highland Guard (Trevelle), Khan's Riders (Odei), Deepwood Rangers (Yova), Bear Warriors (Vaskar). Raised only in the capital, two at a time (the owner's choice, for Arden too when it holds the city), and they join their leader's army (`aiPick`). Arden: one unit of each kind of knight. Ormana's Masked nobles have no limit.
- Pikes: reach 2.9 to the front, -3 to whoever attacks them from the front, horse that charges them is hurt. They beat spears and horse, lose to swords. `duel.py` measures this.
- Every side buys catapults (`aiPick`).
- Map soldiers: each land has its own figures (`figOf`), made with `tools/map3d/nat.py`, `sheetnat.py`, `packnat.py` (Blender, bpy). Soldiers sworn to Arden's banner keep their own look.

## Build 113 (rain, arrows, elites)
- The player raises one elite unit from each foreign capital held; each kingdom still raises two of its own.
- Shots, same on both sides: Archers and Outlaw bowmen 45, Crossbowmen 25, Horse archers and Steppe archers 20, Khan's Riders 22, Deepwood Rangers 50. Before this only the Ormana Steppe archers (20 against 15) had more than the player's like unit.
- Shields (front only, about 60 degrees each side): half the chance of an arrow hit, a quarter less for crossbow bolts. Pikemen, Axemen, Archers, Crossbowmen and Horse archers have none.
- Pikemen against Axemen is about even (7 of 16 test duels).

## Build 114 (hold fire, small screens)
- `u.hf`: a unit told to hold its fire shoots only at a target the player taps. Button `bFire` (Auto fire / Hold fire) shows only when units that shoot are selected. Every battle starts on Auto fire. Enemy units never hold.
- Small screens (owner plays on a Samsung S21, about 800x360 or less): under 1000 px wide the unit cards fill the whole bottom row and the command buttons sit in a row above. `fitScreen` shrinks the map bar (`#ctop`) and the title page until nothing is cut. Title buttons are in two columns, dialogs are wider, and `#cdMore` says when there is more below.
- MainActivity locks the text zoom at 100 so the phone's font size cannot push buttons off.
- Tests: `hold.py`, `fit.py`, `cam2.py`.

## Build 115 (every screen size)
- Tablets (1001 to 1700 px wide) use the same two rows as phones. Custom battle: choices first, Start buttons pinned (`#pGo`), instructions underneath. `fitScreen` now measures the Menu button itself.
- `dev.py` checks 11 screen sizes, from 640x360 to 1480x924 with foldables, over the title, custom battle, map, dialogs and battle. Run it after any layout change.

## Build 116 (no "Part 2" before the lock)
- The card after the prophecy is now "A king's choice", and Holm's message no longer says Part 2. For the player Part 1 lasts until the lock; the lock message says "This is where Part 1 ends". In the code `CS.part===2` still starts at the prophecy: do not change that, saves depend on it.

## Build 117 (landings, fall back, ten units)
- Ormana lands only at regions in `SHORES` (18 with a real coast, nearest to Ormana first). Never inland. Owner's rule. If no shore is free the wave waits.
- `u.sk` and button `bSkir` (Stand / Fall back): in field battles only, never in sieges, shooting units of the player step back about 22 m from enemy foot within 18 m, blended towards the nearest own foot, then turn and shoot. Five times a battle (`SKMAX`), the same as the enemy's archers. Foot archers do not run from horsemen. Off by default.
- No army may hold more than ten units. Cause of the 29-unit armies: `recGo`/`recBack` put every returning soldier of a sworn kingdom in one army. `capArmies()` (run at every save, on load and there) splits the rest into new armies next door. During a battle reinforcements are joined into one list: `BJ` marks that, and `cSaveStr` writes the armies apart.
- Tests: `land.py`, `skir.py`, `cap.py`, `big2.py`. Note that `boot()` in the test helper replaces `endGame`.

## Build 118 (Ormana burns only undefended towns)
- Owner's rule: a landing takes and burns a town only if no army stands there. The shore named by the spy (`landAt`) is skipped when any army is on it, and `ormSack` gives a town back if its own army is still in it. A town whose army is beaten in battle is still burned. Test: `burn.py`.

## Build 119 (horse archers fall back)
- With Fall back on, mounted archers (Horse archers, Khan's Riders) ride back 42 m from any enemy within 30 m, horsemen included, up to ten times. Foot archers are unchanged (22 m, 18 m, five times, foot only). The enemy's horse archers keep their old behaviour. Test: `skh.py`.

## Build 120 (archers outrange crossbows)
- Archers and Outlaw bowmen range 100 m (was 80), Deepwood Rangers 120 (was 100), Crossbowmen stay at 60. Same on both sides. Archers against Crossbowmen that must walk in: 119 of 200 won, 29 before. Up close crossbows still win. Sieges measured the same.
- The owner turned down shooters stepping forward by themselves when outranged. Do not add it.
- Enemy arrows are not stronger than the player's (2,000 mirror duels: 965 v 1,025). Yova's commanders have the bowmaster trait on purpose.
- Tests: `bows3.py`, `bows6.py`, `bala.py`.

## Build 121 (memory: the app froze and closed in battle)
- The owner's S21 froze and closed three times in battles. No endless loop was found (10 battles, worst step under 20 ms); the likely cause is memory. Coloured soldier sheets for both sides (all of them) plus the campaign map's canvases took 322 MB, about 500 MB with allies.
- Now `sprG` makes a coloured sheet only when a soldier in the battle wears it, `campFree` puts the map's canvases away at the start of a battle, `sprFree` clears the sheets after it. 82 MB for a normal battle, about 260 MB with five allied kingdoms. Keep it that way: check with `mem2.py` after adding art.
- `tbt_run` in storage marks a battle in progress. If the game opens and finds it, it writes "closed during a battle" in the problem report, and from the second time `LOWMEM` is on.
- Tests: `mem2.py`, `hang.py`, `look.py`.

## Build 122
- The Iron Mask fights on the mainland. Maskhold guard has no General's guard (old saves changed on load in `maskArmy`). If his host is lost before he met Caelan (`P.parley`), `ormWave` or `maskLand` brings him back; no ending while `maskDue()`.
- Winter sieges: ram and catapult crews have no kit, so the cloak check threw in `drawMan` when zoomed in, and men, flags and the selection ring after them were not drawn. Fixed; the battle loop also catches errors. Tests: `ms4.py`, `ms5.py`, `maskt.py`.
- LOWMEM now on for phones reporting 4 GB or less. Darker edge on the selection ring.

## Build 123
- Small screens: story text is smaller under 480 px high and is cut into pages that fit (`pagesOf` in `playScenes`), with reading time by length instead of a 16 s limit. Notices wrap and stay longer. Dialogs are wider. Tests: `words.py`, `words2.py`, `dev.py`.

## Build 124
- Title button "Watch the ending again" (`endWatch`), shown once a campaign is finished. The finished save is kept in `tbt_end` (`endKeep`, also picked up from an old finished save). While `REPLAY` is on, `cSave` and `legacySave` write nothing. Test: `endw.py`.

## Build 125
- Ending: Holm invented the king's last word alone, to have a king he could steer (no bargain with Caelan). Thorne's "inevitable" scene comes right after the search for the mask. The statue scenes play in the ending when the player was not High King. Yrsa runs through the kitchens with him and has her own long sword.

## Build 126
- Throne scene: the bride is not beside the king, only the wedding is announced. Kitchen scene back to the king alone. The owner does not want new pictures for these.

## Build 127
- Title button "Cutscenes" (`#gal`, `galDraw`): every scene shown by `playScenes` is kept in `tbt_seen` (`seenAdd`), across campaigns. Six small pictures a page, paintings let go after drawing. `GALL` is the story order; pictures not in it are added when seen. `seenSeed` fills it once from a finished save by reading the ending with `COLLECT` on. Test: `gal.py`.

## Build 128
- Queen Maren's betrothal has its own painting (`betrothal`); `wedding` is now only the wedding. Betrothals already in `tbt_seen` move over in `seenGet`.

## Build 129
- Way-finding in cities: the search from a square is kept and continued (`rtTree`, `rtGrow`, `rtMask`), same answers as before (`same.py`), slowest step 55 ms to about 16 ms on the test computer.
- The player's foot soldiers sent at an enemy inside whole walls bring ladders (`ladderIn`); horsemen say why they cannot. Before, they stood at the wall in silence. Only side 0.
- Tried and dropped: putting the map soldiers away during battle (`fix129_rejected.py`, saved 5 MB, then grew each battle), drawing shadows and weapons from small stamps (slower). True memory in use is about 300 MB (`memdump.py`), not the 500 to 700 MB seen as resident size.
- Before every release run `tools/tests/check_all.sh`.

## Build 130
- The veterans' petition has its own painting (`veterans`), seen through the player's eyes. A scene can set `hold` (seconds) to show the picture alone before the words fade in. Test: `vet.py`.

## Build 131
- The mother's letter (`mother`) comes for certain on turn 3 while Osric is free. Matters that can be lost for good (`KBSOON`) are offered before those that can be heard at any time. Test: `mom.py`; `evs.py` lists every matter and when it can come.

## Build 132
- Osric beaten a second time (after a pardon or exile) is brought before Caelan again: `osricAgain`, called in `p2Check`, once (`P.osr2`). New fate `tower`. His mother answers if she was promised his life. Test: `osr.py`.
- Isolde's visit (`widowbran`) comes for certain once Caelan's army stands beside Bran's land, from turn 4. What follows from the player's word (`isoldesons`, `rooklord`, `osrictalks`) comes as soon as it is due. Test: `sons.py`.

## Build 133
- Bran holds one city beside Calder and is usually the first to fall, so Isolde comes from turn 2. If she never came or was refused, `isoldelate` brings her and the boys after his death (`CS.branT`, so not in saves where he died before this build). Test: `sons.py`.
- Cannot be reached since the in-battle decisions were removed: `osrictalks` (Osric's secret) and `rooklord`. The owner has been asked about bringing back Osric's secret. No scene for Osric's family (owner's decision).

## Build 134
- The woman with the key is now Varen's secret mistress Isolde, with two sons (owner's decision; Bran has no family scene any more). `varenwoman` from turn 4, `varensons` if she was sworn to, `varenlate` if not. Flags `CS.vw`, `CS.varenSons`, `CS.varenT` (set at the coronation). `isoldesons` stays only for wars where Bran's wife was already sworn to. Test: `sons.py`.
- A brother killed in battle is marked dead in the battle result, not in `broTake`. Do not hang story on `broTake` alone.

## Build 135
- The story of the brothers' women and sons (Isolde, Bran's or Varen's) is removed for good, with its picture. The owner does not want it back. Test: `gone.py`.
- Wanted: a picture of Caelan fallen in battle for `caelanDies('battle')`, which now uses `defeat`.

## Build 136
- 31 achievements (`ACHS`), kept in `tbt_ach` apart from the saves. Counts add up over campaigns; each campaign has an id (`CS.aid`), so reloading an older save never counts twice. A banner (`#achB`) drops down after the battle, scenes and dialogs, with `www/sfx/cheer.mp3`. The title screen has an Achievements page: unlocked in gold, locked greyed out with the name only, story ones "Hidden".
- Conqueror needs 20 regions held at the same time in one campaign.
- Battle sounds were built and tried, and the owner did NOT like them. Battles keep music only. Do not bring them back unless asked.

## Build 137
- Caelan's death in battle has its own scenes: `caelanfallen` (Holm holds his hand) before Holm's betrayal, `caelanrain` (alone in the rain) after it (`P.holmR||P.holm`). Losing every land keeps the empty battlefield (`defeat`).
- Ormana holding the mainland too long: "Black sails over Ethrann" (new `ormwins`, the Iron Mask from behind) and then "Carried off by Ormana" (`taken`). The words were agreed with the owner.

## Build 138
- The Seer's last words: Caelan knew Holm lied and let him go on, and Holm bribed the few lords who stood close enough to know it (not all of them) to stay silent. Owner's idea and wording. The opening scene is unchanged.

## Build 139
- The war of the brothers is fought over 12 counties (`PROVC`, `CS.cty`, `cty()`), new campaigns only. Older saves in Part 1 keep the five regions. `provSet(k)` swaps the map: '1' five regions, 'c' counties, '2' whole mainland. `ctyMerge()` turns the counties back into five regions in `p2Begin`, and `camReveal()` pulls the camera back. Outside Arden is dark (`fogMake`).
- Lords (`LORDT`): beat a lord's men (`garrison0`, army flag `ld`) or send a rider (`lordTalk`: Honour, Dread or silver, one a season). His men (unit flag `ld`) take no pay and no grain, go home if the county is lost and when the war ends. `lordsNow()` runs after anything that moves borders.
- Retinue and levy: Militia and Peasants (`LEVY`) lose heart once the trained men on their side are broken (`retGone`). Trained recruits only in Calder, one unit a season; all armies refill half as fast.
- Bran and Varen escape once if they still hold two more counties (`broSlip`).
- `camp.py` plays the war by itself (k=1.5 average player, k=2.2 good player). Build 138: about 9 and 6.5 seasons, 5 of 40 and 0 of 40 lost. Build 139: about 18 and 12.5 seasons, 31 of 80 and 5 of 80 lost. Target is 1.5 times, so it may need easing after the owner has played it.
- FOR LATER (owner's idea, 31 Dec, not to be built until asked): a scene where Caelan can choose to have his brothers' children killed, so nobody can claim the throne in their name. This replaces the earlier "no scene for the children" rule. Nothing graphic.

## Build 140
- `sceneMus`: a scene with a song of its own always starts it, even right after another scene (it kept the old song if it began within 2.5 seconds, for example after skipping the training).

## Build 141
The lords of build 139 are gone (owner: crowded, hard to understand). The 12 regions stay. Each brother has two armies: a host that attacks, and a home army (`a.hm`, `homeOf`, `homeArmy`) that only moves inside its own homeland. Caelan has one. Osric's are the largest; he sits in Aurenhall with the home army. `homeMigrate` converts saves from 139/140 (`CS.two`).
At most two armies stand in a region (`roomFor` refuses a march, `twoMax` moves a third next door on save). The map starts closer (`VZ`), armies are drawn smaller (`AS`), and `campSpot` keeps men inside their own region. Places without walls are villages (`villImg`), only walled places look like cities.
DIFFICULTY: the owner wants it challenging and will judge it himself. Do not ease it unless he asks. Campfires for troop numbers were shown and rejected.

## Build 142
How many armies stand in a region follows its size (`regArea`, `capOf`): 2, 3 or 4, measured again when the map changes; Maskhold is always 3. Applies to every nation.
Towns without walls are a 3D picture in the castles' style (`VILP`, rendered by `tools/map3d/vil.py`, roofs dyed by `tintImg`). The owner chose this over drawn towns and castles.

## Build 143
New pictures: the joust is two scenes now (`spear` = the king in full armour, no crown; `lance` = the stranger charging, plain European armour, never an Ormana mask or sign), `fall`, `crowns`, `pl_c_take` and `pl_c_defiant` (same picture, Caelan's real face), `caelanrain` redrawn by Gemini.
Still to come: `rising` with Ormana's big ships and proper Arden soldiers (tall red shields with crossed spears, never round), `q_corvin`, then the soft ones: dl_well, knife, q_hostage, surrender, holm, seer, ethrann (small boats, needs the big ships), hunt.
Ormana's ships are always the huge high-sided black-sailed ones. The owner wants the trailer (`trailer.py`) made again only when all pictures are in: no Iron Mask in it, "And across the sea, an unknown evil waits", "Battles of up to 1,000 men".
Idea waiting for a yes: besiege towns too (2 seasons of food, 3 for farming towns), or fight in the open.

## Play Store plan

Agreed so far: personal developer account, $2 once, no adverts, lock as in Build 104. The owner is getting ready: card, ID, developer name, public contact email and at least 12 testers with Android phones (14 days in a row). Work continues on 1 January 2027.

1. Owner opens the Google Play account ($25, ID check).
2. Make a separate Play Store version, leaving the test version as it is. The owner has not yet said yes to this split: ask first. It needs:
   - no in-game updater (Google does not allow a Play game to update itself);
   - a new private signing key, NEVER put in this public project. Phones with the test version must copy their save code, delete it, then install the Play one;
   - the privacy policy inside the game and on a web page;
   - a Credits button on the title screen (several songs need the maker named, see `www/music/CREDITS.txt`);
   - Google Play billing connected to `window.TBTPAY`, then `PAYON=true`;
   - an app bundle (AAB) and rising version codes.
3. Closed test with the 12 testers for 14 days, then apply to publish.
4. Close the free routes: this public project, the APK on the releases page and the frozen laptop version. Phone updates of the test version stop when the project goes private.
5. A full playthrough on a real phone by the owner. Watch: 12 Ormana armies, map speed, Maskhold, missing pictures (Menu > Pictures should say 130 of 130).
