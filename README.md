# Vlastimil Novak

My personal academic website: research, publications, teaching and talks.

The site is plain HTML and CSS. Open `index.html` to view it.

## Making changes

The pages are written by the Python scripts in `source`. They need only Python 3, no extra packages.

- `source/scene.py`: draws the interactive rhizosphere picture and the page icons
- `source/build.py`: holds the page texts and writes every HTML page
- `source/check_links.py`: checks the links between the pages; should end with "bad: 0"
- `source/preview.py`: makes the picture shown when a link is shared (needs a Mac with Google Chrome); run it only when the ecosystem picture changes
- `source/cv.html`: the CV, text and layout in one file
- `source/make_cv.py`: turns it into `CV_Vlastimil_Novak.pdf` (also needs a Mac with Google Chrome); run it only when the CV changes

After a change, run:

    python3 source/build.py
    python3 source/check_links.py

Edit `style.css` directly. Change page texts in `source/build.py`, not in the HTML pages, which are rewritten at every build.

## Credits

The idea of an interactive isometric scene as a menu was inspired by [Cecilia Baldoni's website](https://cecibaldoni.github.io) (design CC BY 4.0). The illustrations, text and code here are original.

Portrait photo: Shannon Kelli/Berkeley Lab, © The Regents of the University of California, Lawrence Berkeley National Laboratory.
