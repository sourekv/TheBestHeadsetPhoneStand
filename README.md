# The Best Headset Phone Stand

[English](#english) | [Česky](#česky)

## English

A 3D-printed desk stand that holds both a headset and a phone.

It is based on [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) by Helg (Helgaiden), which combines a headphone stand and a phone stand.

![Original and remix](output/preview.png)

### What is changed

The headset frame is Helg's original, only the round cable hole in the back is replaced by an arched opening down to the base, the same shape as the cutouts in the holder. The phone holder is redrawn to match the frame:

- a 12 mm band with slots instead of a thin sheet (the frame band is 20 mm)
- the round braces are gone
- rounded edges and the same width taper as the frame, including the ledge ends next to the cable cutout
- the ledge hangs above the base as high as in the original, leaving room for the cable; being thicker, it holds the phone about 9 mm higher
- the phone angle and the room for the phone stay the same

### Printing

File: [output/headset-phone-stand.stl](output/headset-phone-stand.stl)

Print it lying on its side, diagonally on the bed (about 118 x 220 mm footprint, 99 mm high), **with supports**. The holder is about 11 mm narrower than the frame on each side, so its lower side rests on supports, and so does the upper side of the cable cutout. The slots print without supports.

### Building the model

The original files are not in this repository. Download `the-best-headset-phone-stand.3mf` from Printables into the folder `original`, then:

```
pip install numpy trimesh manifold3d shapely
python scripts/build.py
```

The dimensions of the new holder are at the top of [scripts/build.py](scripts/build.py).

### Credits

| Model | Author | License | Role |
|---|---|---|---|
| [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) | Helg (Helgaiden) | CC BY-NC-SA 4.0 | the model this project starts from |
| [Modern Headphone Stand](https://makerworld.com/en/models/378911-modern-headphone-stand) | Mango Makes | CC BY-NC-SA 4.0 | headphone part of Helg's remix |
| [Yet Another Phone Stand](https://www.thingiverse.com/thing:5850477) | tarddavid | CC BY | phone part of Helg's remix |
| [Phone Stand](https://www.thingiverse.com/thing:2120591) | GoAftens | CC BY | the model tarddavid's stand is remixed from |

Helg has also published a [newer version](https://makerworld.com/en/models/2343325-the-new-best-headset-phone-stand) that needs fewer supports.

## Česky

3D tištěný stojánek na stůl, který drží sluchátka i telefon.

Vychází z modelu [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) od autora Helg (Helgaiden), který spojuje stojan na sluchátka a stojánek na telefon.

![Původní model a remix](output/preview.png)

### Co je jinak

Rám na sluchátka je Helgův původní, jen kulatou díru na kabel vzadu nahradil otvor s obloukem nahoře a rovně až k podstavci, stejný jako výřezy v držáku. Držák telefonu je překreslený, aby k rámu ladil:

- 12mm pás s drážkami místo tenkého plechu (pás rámu má 20 mm)
- kruhové výztuhy zmizely
- zaoblené hrany a stejné zužování šířky jako u rámu, včetně konců lišt u výřezu na kabel
- lišta visí nad podstavcem stejně vysoko jako v originále, takže je pod ní místo na kabel; protože je silnější, drží telefon asi o 9 mm výš
- sklon telefonu i místo pro něj zůstávají

### Tisk

Soubor: [output/headset-phone-stand.stl](output/headset-phone-stand.stl)

Tiskne se naležato na boku, na desce úhlopříčně (půdorys asi 118 x 220 mm, výška 99 mm), **s podpěrami**. Držák je z každé strany asi o 11 mm užší než rám, takže jeho spodní bok leží na podpěrách, stejně jako horní strana výřezu na kabel. Drážky se tisknou bez podpěr.

### Sestavení modelu

Původní soubory v repozitáři nejsou. Stáhněte `the-best-headset-phone-stand.3mf` z Printables do složky `original` a spusťte:

```
pip install numpy trimesh manifold3d shapely
python scripts/build.py
```

Rozměry nového držáku jsou na začátku souboru [scripts/build.py](scripts/build.py).

### Autoři

| Model | Autor | Licence | Role |
|---|---|---|---|
| [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) | Helg (Helgaiden) | CC BY-NC-SA 4.0 | model, ze kterého projekt vychází |
| [Modern Headphone Stand](https://makerworld.com/en/models/378911-modern-headphone-stand) | Mango Makes | CC BY-NC-SA 4.0 | část na sluchátka v Helgově remixu |
| [Yet Another Phone Stand](https://www.thingiverse.com/thing:5850477) | tarddavid | CC BY | část na telefon v Helgově remixu |
| [Phone Stand](https://www.thingiverse.com/thing:2120591) | GoAftens | CC BY | model, ze kterého vychází stojánek od tarddavid |

Helg vydal také [novější verzi](https://makerworld.com/en/models/2343325-the-new-best-headset-phone-stand), která potřebuje méně podpěr.

## License

[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSE) (CC BY-NC-SA 4.0).

## AI Disclosure

This project is created with the help of Claude Code (Anthropic).
