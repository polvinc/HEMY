# Order 2 of 4: printed parts

[Before you order](README.md) · [1. Machining](1-machining.md) · **2. Printing** · [3. Boards](3-boards.md) · [4. Shops](4-shopping.md)

**3 models, 3 pieces, about $3.** Plastic: PETG on your printer, white nylon from a service.

| You print | Download |
|---|---|
| on your own printer | **[STL files](../downloads/HEMY-v2.0_2-printing_STL.zip?raw=true)** |
| with a service, for example [jlc3dp.com](https://jlc3dp.com/) | **[STEP files](../downloads/HEMY-v2.0_2-printing_STEP.zip?raw=true)** |

Any filament or resin printer will do: these parts carry no load.

## Do this

1. Download the zip of your line and unpack it: 3 files.
2. **Your printer:** print each STL file once. Do not turn the files: they already lie the right way on the bed of the printer. B02 needs supports.
3. **A service:** upload the 3 STEP files, not the zip. Quantity 1 each. For each line, choose the plastic yourself: **white SLS nylon** at [JLC3DP](#at-jlc3dp). Then paste the [text](#text-to-paste) into the remark of B02.

## Parts to order

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Each | Files |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <img src="../pictures/parts/B01.png" width="110" alt="Saddle board cover"> | B01 | 1 | Saddle board cover | PETG or nylon | 25 x 32 x 5 | Flat face down | $1 | [STL](../stl/B01%20Saddle%20board%20cover.stl?raw=true), [STEP](../step/B01%20Saddle%20board%20cover.step?raw=true) |
| <img src="../pictures/parts/B02.png" width="110" alt="GPS cover"> | B02 | 1 | GPS cover | PETG or nylon | 29 x 42 x 4.5 | Text on top. Supports in the pocket below, 24 x 24 mm | $1 | [STL](../stl/B02%20GPS%20cover.stl?raw=true), [STEP](../step/B02%20GPS%20cover.step?raw=true) |
| <img src="../pictures/parts/B03.png" width="110" alt="GPS antenna bracket"> | B03 | 1 | GPS antenna bracket | PETG or nylon | 43 x 7 x 10 | On its long edge | $1 | [STL](../stl/B03%20GPS%20antenna%20bracket.stl?raw=true), [STEP](../step/B03%20GPS%20antenna%20bracket.step?raw=true) |

**B02 covers the GPS antenna:** do not use a plastic with carbon or metal in it.

> [!WARNING]
> **Never print A01 to A12.** They are the [aluminium parts](1-machining.md), and they carry the load.

## Text to paste

<!-- text: 2-printing -->
```text
HEMY v2.0 telescope mount: 3 models, 1 piece of each.
PETG, white nylon or a similar plastic. The parts carry no load.
B02 covers a GPS antenna: no plastic with carbon or metal in it.
```

## At JLC3DP

Read on the pages of [jlc3dp.com](https://jlc3dp.com/3d-printing-quote) on 25 December 2026. Nobody has ordered these files there yet.

- **There is no PETG on its order page.**
- **ASA, ABS and PLA: only parts of 30 × 30 × 10 mm or more.** B01, B02 and B03 are smaller, so the web page should refuse them.
- **Nylon and resin: parts of 5 × 5 × 5 mm or more, or 10 × 2 × 2 mm.** The three parts pass. Take white SLS nylon, `1172Pro` or `3301PA`: white, because a black plastic can contain carbon, and B02 covers the antenna.
- It takes STEP and STL files. **For nylon, send the STEP file.** For ASA or PLA, send the STL file: it already lies the right way for the print.
- It takes 10 files at a time, with one part in each file. The name of a file must have less than 50 characters, without a comma.

## When it arrives

1. Count 3 pieces.
2. Try an M3 screw in the holes. Too tight? Open them to 3.2 mm.

## Details

- **The material and the print directions are proposals.** The author did not note them.
- **B01** closes the pocket under the saddle. You need it with or without the saddle sockets.
- **B02** goes on the top plate, **B03** under it. They hold the GPS antenna between them.
- **With the top plate A05b,** which has no antenna openings, B02 and B03 have no place (read in the 3D files).

Next: [Order 3 of 4: circuit boards](3-boards.md)
