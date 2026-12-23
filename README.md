# Zoo Topple: iPhone app (Home Screen web app)

This folder is the complete game. Put it on any free website host, open it once on your
iPhone, and add it to your Home Screen. After that it opens full-screen with its own icon,
and it works **with no internet** (in the car, on a plane).

It needs an **https** address to work offline. Both hosts below give you one automatically.

## Step 1: Put the folder online (pick one)

### Option A: Netlify (easiest, about 5 minutes)
1. Make a free account at netlify.com.
2. Find the option to deploy manually (look for **Add new site** or **Add new project**, then **Deploy manually**).
3. Drag this whole `zoo-topple-app` folder onto the page.
4. Netlify gives you an address like `https://something-random.netlify.app`.
   You can rename it under the site settings (for example `my-zoo-topple.netlify.app`).

### Option B: GitHub Pages
1. Make a free account at github.com.
2. Create a **New repository** named `zoo-topple`. Set it to **Public**: free Pages sites need a public repository.
3. On the new repository page, click **uploading an existing file**. Drag in *everything inside*
   this folder, including the `lib`, `fonts` and `icons` folders. Then click **Commit changes**.
4. Go to **Settings > Pages**. Under "Build and deployment" choose **Deploy from a branch**,
   pick **main** and **/ (root)**, then click **Save**.
5. After a minute or two the address shows at the top of that page:
   `https://YOUR-USERNAME.github.io/zoo-topple/`

## Step 2: Install it on the iPhone
1. Open the address in **Safari** (other browsers can't add web apps on every iOS version).
2. Tap **Share**, then **Add to Home Screen**, then **Add**.
3. Open Zoo Topple from the new icon **once while online**. That saves every file to the phone.
4. Turn the phone sideways and play. From now on it works without internet.

Do the same on an iPad or another family phone. Each device keeps its own stars and progress.

## Good to know
- **Sound** should play even when the iPhone's silent switch is on (newer iOS versions allow
  this). To keep it quiet, use the Music, Sound effects and Voice switches in the game's Settings.
- **Who can see it:** anyone who has the address can play it. Nobody can find it unless you share it.
  The game collects nothing and sends nothing anywhere. Progress stays on each device.
- **Deleting the Home Screen icon** also deletes that device's saved progress.

## Updating the game later
When the game changes (in the `zoo-topple` folder next to this one):
1. Run `python build.py` in this folder. It copies the new game in and marks the offline copy as out of date.
2. Upload the folder again: drag it onto Netlify's **Deploys** page, or upload the changed files to GitHub.
3. On the phone, open the app while online. It downloads the update in the background,
   and the next time you open it you get the new version.

## What's in here
| File | What it is |
|------|------------|
| `index.html` | The game |
| `voice.mp3`, `voice.json` | Recorded narration |
| `lib/matter.min.js` | Matter.js physics engine 0.19.0 (MIT license, notice inside the file) |
| `fonts/fredoka-latin.woff2`, `fonts/OFL.txt` | Fredoka font and its SIL Open Font License |
| `icons/` | Home Screen and app icons |
| `manifest.webmanifest` | App name, icon and full-screen setting |
| `sw.js` | The offline helper that saves the game on the phone |
| `build.py`, `sw.template.js` | Used to rebuild after changes. Uploading them is harmless |

Voices were made with Kokoro text-to-speech (Apache 2.0 license).
