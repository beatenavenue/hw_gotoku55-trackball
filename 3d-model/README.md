English | [日本語](README_ja.md)

# 3D models

This folder has the 3D models of GOTOKU-55. You do not need to print all of them.  
To choose the parts for your build, see [3D printed parts](../docs/BUILD.md#3d-printed-parts) in the build guide.

- **STL** files are for 3D printing. When you open one on GitHub, you can also look at it in 3D.
- **STEP** files are CAD data. Use them for metal printing, or when you want to change the shape.

## Parts to print

### Arm

Choose one version. The two split versions use the same floor (the cover over the sensor lens).

| Name | Version | Material | Files |
|---|---|---|---|
| `gotoku55-arm` | Ball bearing, one-piece version | PLA | [STL](gotoku55-arm.stl), [STEP](gotoku55-arm.step) |
| `gotoku55-arm-split-metal` | Ball bearing, split version | Metal | [STL](gotoku55-arm-split-metal.stl), [STEP](gotoku55-arm-split-metal.step) |
| `gotoku55-btu-arm` | BTU, split version | Metal | [STL](gotoku55-btu-arm.stl), [STEP](gotoku55-btu-arm.step) |
| `gotoku55-arm-split-floor` | Floor for both split versions | PLA | [STL](gotoku55-arm-split-floor.stl), [STEP](gotoku55-arm-split-floor.step) |

### Case

You can use this case or the original small-btu v4 case. The top and the bottom are a set. You cannot mix them with the v4 top or bottom.

| Name | Part | Files |
|---|---|---|
| `gotoku55-case-top` | Case top | [STL](gotoku55-case-top.stl) |
| `gotoku55-case-bottom` | Case bottom | [STL](gotoku55-case-bottom.stl), [STEP](gotoku55-case-bottom.step) |

### Back button parts (optional)

These parts raise the four back buttons by 12 mm. Glue them onto the buttons. Each file has all four parts.

| Name | Use with | Files |
|---|---|---|
| `btnplus` | Ball bearing arms | [STL](btnplus.stl) |
| `btnplus-btu` | BTU arm (the outer two are cut so that they do not touch the arm) | [STL](btnplus-btu.stl) |

## Models for reference

These are not for printing.

| Name | What it shows | Files |
|---|---|---|
| `gotoku55-assembled` | The GOTOKU case, the one-piece arm, `btnplus` and a 55 mm ball, put together. The bearings are not included. | [STL](gotoku55-assembled.stl) |
| `gotoku55-btu-assembled` | The GOTOKU case, the BTU arm with the floor, BTUs, `btnplus-btu` and a 55 mm ball, put together. | [STL](gotoku55-btu-assembled.stl) |
| `IS-05SNM` | A mock-up of the IGUCHI IS-05SNM, a small BTU. It is for checking the layout. | [STL](IS-05SNM.stl) |

## Position and orientation

All models except `IS-05SNM` use the same coordinates. If you load several of them into one CAD project, they line up as in the finished trackball.

- The unit is mm.
- +Y is the back, and +Z is up.
- The center of the ball is at (0, -11.07, 59).

This is not always the right orientation for printing. For example, turn the case top upside down before you print it.

## Script for the BTU arm

[gotoku55_btu_arm.py](gotoku55_btu_arm.py) makes `gotoku55-btu-arm` with [CadQuery](https://github.com/CadQuery/cadquery). You need it only when you want to change the shape. The dimensions are at the top of the script.

```sh
pip install cadquery shapely trimesh
python gotoku55_btu_arm.py
```

It reads `gotoku55-arm-split-metal.step` in this folder and uses its base. It overwrites the STL and STEP files of `gotoku55-btu-arm`.

## License

This license covers the files in this folder. For the full text, see [LICENSE](../LICENSE).

Copyright (C) 2026 Kotaro WAJIKI  
Based on ploopy-adept-small-btu v4 and v5, Copyright (C) Fabricio Bastian  
Licensed under the GNU General Public License v3.0
