# Calculator Master — GUI preview

## Start the application

You need Python 3.9 or newer. No extra Python packages are needed.

Open a terminal in this folder and run:

```bash
python3 calculator_gui.py
```

On Windows, you can use `python calculator_gui.py` or `py calculator_gui.py`.

The application opens in your normal web browser and runs on your own computer. If it does not open automatically, copy the address printed in the terminal into your browser. Keep the terminal open while using the application; press `Ctrl+C` in the terminal to stop it.

The left-hand calculator supports mouse and keyboard. The Function lab provides the functions in the supplied `operations` folder, grouped by category. Trigonometric functions take angles in radians, and inverse trigonometric functions return radians. Recent calculations remain on the screen for the current session.

## Add the interface to an existing Calculator Master repository

Copy these new items to the root of the repository, next to its existing `operations` folder:

- `calculator_gui.py`
- the `calculator_gui` folder
- optionally this `README_GUI.md`

The preview also includes the original `operations` folder so it can run immediately. Do **not** copy that folder over your repository's existing one. The original student files have not been modified.

The archive supplied for this preview did not contain `operations/add.py`. Until one is added, the interface uses a simple local addition fallback. If an `operations/add.py` file with an `add(a, b)` function is added later, the interface uses that function instead.

The interface calls the supplied operation functions for calculations, and shows an error when a function rejects an input. It does not silently change their mathematical behaviour. In particular, the supplied `arccosine` function currently rejects negative inputs, even though some of them are valid mathematical inputs for inverse cosine. If operation files are missing or have changed names in another copy of the project, the affected functions may be unavailable until the mapping in `calculator_gui.py` is updated.
