# choc-pbs

PBS-inspired low-profile keycaps for Kailh Choc v1 switches.

![Caps in a raked sand garden](caps.jpg)

Status 2026-12-23: these caps have not been printed yet. Print one `1u` and try it on a switch before you print a set.

## Caps

![All sizes](sizes.jpg)

Every size has two tops. `NAME` has a dish. `NAME-convex` is rounded, for thumb keys and space bars.

| Cap | Size | Stabilizer |
| --- | --- | --- |
| `1u` | 17.5 x 16.5 mm | |
| `1.25u` | 22.0 x 16.5 mm | |
| `1.5u` | 26.5 x 16.5 mm | |
| `1.75u` | 31.0 x 16.5 mm | |
| `2u` | 35.5 x 16.5 mm | 2u |
| `2.25u` | 40.0 x 16.5 mm | 2u |
| `2.75u` | 49.0 x 16.5 mm | 2u |
| `3u` | 53.5 x 16.5 mm | 2u |
| `6u` | 107.5 x 16.5 mm | 6.25u |
| `6.25u` | 112.0 x 16.5 mm | 6.25u |
| `7u` | 125.5 x 16.5 mm | 6.25u |
| `2u-vertical` | 17.5 x 33.5 mm | 2u, turned by 90 degrees |
| `iso-enter` | 26.5 x 33.5 mm | 2u, turned by 90 degrees |

Three more `1u` caps have a mark for the index finger:

| Cap | Mark |
| --- | --- |
| `1u-bar` | Raised bar, 4.6 x 1.1 mm, 0.4 mm high |
| `1u-dot` | Raised dot, 1.7 mm wide, 0.45 mm high |
| `1u-homing` | Deeper dish, 1.1 mm instead of 0.8 mm, no bump |

- The caps are 3.0 to 3.2 mm high without the stem. PFF caps are 4.0 mm high and PBS caps 7.5 mm.
- Key spacing: 18 x 17 mm (Choc spacing). On a board with 19.05 mm spacing the gaps are 1.6 to 2.6 mm wide, and wider next to large caps.
- Stem: two prongs of 1.15 x 2.95 mm, 5.71 mm apart. The caps do not fit MX or Choc v2 switches.

Every cap is in `step/` for changes and in `stl/` for printing.

## Stabilizers

Kailh makes two plate-mount stabilizers for Choc v1, 2u and 6.25u. The sockets in the caps are made from its drawing:

| Kailh stabilizer | Distance between the two stems |
| --- | --- |
| 2u | 24 mm |
| 6.25u | 76 mm |

- The switch is in the middle of the cap. In the `iso-enter` it is in the middle of the lower part, 1.25u wide.
- MX stabilizers do not fit. The wires for 3u, 6.25u and 7u have other lengths.
- A cap from 2u to 3u also works without a stabilizer, but it tilts when you press it at the end.

## Print

The prongs are the critical part. They hold the cap in the switch, and they can break off there.

- Print service: nylon (MJF or SLS, PA12). Order one `1u` first, because the usual tolerance of 0.2 to 0.3 mm can make the prongs too tight or too loose. Then order one `2u` and try it with a stabilizer.
- FDM printer: put the cap on its rear edge. The layers then run along the prongs. Use a 0.4 mm nozzle or smaller.
- Resin printer: use a tough resin. Standard resin is too brittle for the prongs.
- The 6u, 6.25u and 7u caps are long and thin. They can warp in nylon.

If the prongs are too tight or too loose, change `1.15` in the line `prong=` of `choc_pbs.py`. For the stabilizer sockets, change `CROSS`.

## Change the shape

The dimensions are at the top of `choc_pbs.py`. It needs [CadQuery](https://github.com/CadQuery/cadquery) and writes all files in `step/` and `stl/` again:

```sh
python choc_pbs.py
```

## Credits

- Inspired by the PBS and PFF keycaps of [matt3o](https://matt3o.com). This is a separate model, drawn from scratch. It contains no PBS or PFF file, and it is not an official PBS product.
- The stem dimensions follow the [KEA keycaps](https://github.com/klouderone/KEA-choc-keycaps) by klouderone.

## License

Copyright 2026 74k1. License: [CC BY-SA 4.0](LICENSE). You can print, sell and change the caps. Name the source and share your changes under the same license.
