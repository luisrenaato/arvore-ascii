# 🎄 3D ASCII Christmas Tree

A 3D Christmas tree made only of characters, spinning in an animated SVG that works right inside a GitHub README, no JavaScript and no GIF.

<p align="center">
  <img src="arvore.svg" width="100%" alt="3D ASCII Christmas tree spinning, made of characters">
</p>

## ✨ How it works

The tree is a 3D particle cloud: layered foliage, a trunk that grows first, baubles with a highlight, a golden spiral garland, a star on top and presents at the base, all building up in stages and rotating 360° in 20 seconds. Around it, a Christmas scene also in ASCII: snowy mountains, a pine forest, a crescent moon, snow ground and falling snow.

The trick to keep it smooth on a phone: spinning characters share CSS animations by "ring" (same radius and height), changing only the animation delay, which becomes the rotation phase. The static scenery is merged into a few text lines. Result: about 1.4 thousand elements in the whole file, instead of tens of thousands.

## 🛠️ Generate your own

Requires Python 3 with NumPy:

```bash
pip install numpy
python3 arvore.py
```

That generates `arvore.svg`. To put it on your profile, upload the file to your user repository and reference it in the README.

Made by [Luis Renato](https://github.com/luisrenaato) 👨🏻‍💻
