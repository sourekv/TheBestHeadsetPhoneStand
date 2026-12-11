# The Best Headset Phone Stand

[English](#english) | [Česky](#česky)

## English

A 3D-printed desk stand that holds both a headset and a phone.

It is based on [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) by Helg (Helgaiden), which combines a headphone stand and a phone stand.

![Original and remix](output/preview.png)

### What has changed

The headset frame is Helg's original with four clean-ups: the round cable hole in the back is replaced by an arched opening down to the base, the same shape as the cutouts in the holder; the ends of all slots are redrawn as clean semicircles of the same radius (4 mm); the bottom of the wedge gap between the upright and the holder leg is one circle touching both walls; and the rounded side edges are rebuilt with one profile all around the frame and the holder (a quarter circle of 3 mm radius whose lowest part is a 45 degree slope), because the original rounding was uneven and the slicer added thin supports along it at some places only. The phone holder is redrawn to match the frame:

- a 12 mm band with slots instead of a thin sheet (the frame band is 20 mm)
- as wide as the frame, with flush sides, and moved 4 mm forward so the rounded inner corner of the frame stays whole behind it; the back leg runs into the base with the same rounding as the frame
- the round braces are gone, and a small triangular opening lightens the top
- rounded edges and the same width taper as the frame, including the ledge ends next to the cable cutout
- the ledge hangs above the base as high as in the original, leaving room for the cable; being thicker, it holds the phone about 9 mm higher
- the phone angle and the room for the phone stay the same

### Printing

File: [output/headset-phone-stand.stl](output/headset-phone-stand.stl)

Print it lying on its side (about 220 x 122 mm on the plate, 99 mm high). The model is symmetric, so either side can go down. The sides taper by 5 degrees like the original frame, so do not just rotate the model by 90 degrees: in Bambu Studio use Place on face (key F) and click the side face. The holder is as wide as the frame, so then the whole side of the frame and the holder lies flat on the bed. Supports are needed only under the roof of the cable cutouts: lying on its side, each cutout has a flat roof 26 mm wide, too long to bridge, and the cutouts run through the frame upright, both legs of the holder and the ledge (about five support columns with tree supports in Bambu Studio). Everything else prints without supports: the slots, the rounded edges and the ledge end. If the slicer adds thin supports along the edge, check that the model lies exactly on its side face.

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
| [The Best Headset Phone Stand (Printables)](https://www.printables.com/model/903837-the-best-headset-phone-stand) | Helg (Helgaiden) | CC BY-NC-SA 4.0 | the model this project starts from |
| [The Best Headset Phone Stand (MakerWorld)](https://makerworld.com/en/models/486076-the-best-headset-phone-stand#profileId-398728) | Helg (Helgaiden) | Standard Digital File License | the same model on MakerWorld |
| [The NEW Best Headset Phone Stand](https://makerworld.com/en/models/2343325-the-new-best-headset-phone-stand#profileId-2561703) | Helg (Helgaiden) | Standard Digital File License | idea of the phone holder as wide as the headset part |
| [Modern Headphone Stand](https://makerworld.com/en/models/378911-modern-headphone-stand) | Mango Makes | CC BY-NC-SA 4.0 | headphone part of Helg's remix |
| [Yet Another Phone Stand](https://www.thingiverse.com/thing:5850477) | tarddavid | CC BY | phone part of Helg's remix |
| [Phone Stand](https://www.thingiverse.com/thing:2120591) | GoAftens | CC BY | the model tarddavid's stand is remixed from |

## Česky

3D tištěný stojánek na stůl, který drží sluchátka i telefon.

Vychází z modelu [The Best Headset Phone Stand](https://www.printables.com/model/903837-the-best-headset-phone-stand) od autora Helg (Helgaiden), který spojuje stojan na sluchátka a stojánek na telefon.

![Původní model a remix](output/preview.png)

### Co je jinak

Rám na sluchátka je Helgův původní se čtyřmi úpravami: kulatá díra na kabel vzadu je nahrazená otvorem s obloukem nahoře a rovně až k podstavci, stejným jako výřezy v držáku; konce všech drážek jsou překreslené na čisté půlkruhy stejného poloměru (4 mm); dno klínu mezi stojkou a nohou držáku je jedna kružnice dotýkající se obou stěn; a zaoblené hrany boků jsou přestavěné jedním profilem po celém obvodu rámu i držáku (čtvrtkruh o poloměru 3 mm, jehož spodek je 45stupňový sklon), protože původní zaoblení bylo nepravidelné a slicer u něj přidával tenké podpěry jen na některých místech. Držák telefonu je překreslený, aby k rámu ladil:

- 12mm pás s drážkami místo tenké desky (pás rámu má 20 mm)
- stejně široký jako rám, boky lícují, a posunutý o 4 mm dopředu, aby za ním zůstalo celé zaoblení vnitřního rohu rámu; zadní noha přechází do podstavce se stejným zaoblením jako rám
- kruhové výztuhy zmizely a vršek odlehčuje malý trojúhelníkový otvor
- zaoblené hrany a stejné zužování šířky jako u rámu, včetně konců lišt u výřezu na kabel
- lišta visí nad podstavcem stejně vysoko jako v originále, takže je pod ní místo na kabel; protože je silnější, drží telefon asi o 9 mm výš
- sklon telefonu i místo pro něj zůstávají

### Tisk

Soubor: [output/headset-phone-stand.stl](output/headset-phone-stand.stl)

Tiskne se naležato na boku (na desce asi 220 x 122 mm, výška 99 mm). Model je souměrný, takže je jedno, kterou stranou ho položíš. Boky se zužují o 5 stupňů jako u původního rámu, takže model neotáčej jen o 90 stupňů: v Bambu Studiu použij Položit na plochu (klávesa F) a klikni na boční plochu. Držák je stejně široký jako rám, takže pak celým bokem rámu i držáku leží na desce. Podpěry jsou potřeba jen pod stropem výřezů na kabel: na boku má každý výřez plochý strop široký 26 mm, což je na přemostění moc, a výřezy procházejí stojkou rámu, oběma nohama držáku a lištou (v Bambu Studiu asi pět sloupků stromových podpěr). Všechno ostatní se tiskne bez podpěr: drážky, zaoblené hrany i konec lišty. Pokud slicer přidá tenké podpěry u okraje, zkontroluj, že model leží přesně na boční ploše.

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
| [The Best Headset Phone Stand (Printables)](https://www.printables.com/model/903837-the-best-headset-phone-stand) | Helg (Helgaiden) | CC BY-NC-SA 4.0 | model, ze kterého projekt vychází |
| [The Best Headset Phone Stand (MakerWorld)](https://makerworld.com/en/models/486076-the-best-headset-phone-stand#profileId-398728) | Helg (Helgaiden) | Standard Digital File License | stejný model na MakerWorld |
| [The NEW Best Headset Phone Stand](https://makerworld.com/en/models/2343325-the-new-best-headset-phone-stand#profileId-2561703) | Helg (Helgaiden) | Standard Digital File License | nápad na držák telefonu stejně široký jako část na sluchátka |
| [Modern Headphone Stand](https://makerworld.com/en/models/378911-modern-headphone-stand) | Mango Makes | CC BY-NC-SA 4.0 | část na sluchátka v Helgově remixu |
| [Yet Another Phone Stand](https://www.thingiverse.com/thing:5850477) | tarddavid | CC BY | část na telefon v Helgově remixu |
| [Phone Stand](https://www.thingiverse.com/thing:2120591) | GoAftens | CC BY | model, ze kterého vychází stojánek od tarddavid |

## License

[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSE) (CC BY-NC-SA 4.0).

## AI Disclosure

This project is created with the help of Claude Code (Anthropic).
