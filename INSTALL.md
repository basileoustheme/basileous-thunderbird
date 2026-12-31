# Installing Basileous for Thunderbird

## From a release file

1. Download the `.xpi` for the variant you want from [`releases/`](releases/). In Firefox, right-click the download and choose **Save Link As…**, otherwise Firefox tries to install it itself.
2. In Thunderbird, open **Add-ons and Themes**.
3. Click **⚙ → Install Add-on From File…** and pick the `.xpi`.
4. Open **Themes** and enable Basileous Dark or Basileous Light.

## From source (temporary)

1. Clone this repository.
2. In Thunderbird, open **Add-ons and Themes → ⚙ → Debug Add-ons**.
3. Click **Load Temporary Add-on…** and choose `Addon/dark/manifest.json` or `Addon/light/manifest.json`.

The theme stays until you restart Thunderbird.

## Build the packages

```sh
python3 scripts/build.py
```

This checks both manifests and writes the `.xpi` files to `releases/`. To publish, upload each one at <https://addons.thunderbird.net/developers/>.
