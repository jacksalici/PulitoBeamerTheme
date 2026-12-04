# Build settings for the demo (the theme itself needs none of this).
# Pulito needs LuaLaTeX; SyncTeX and file:line errors for editors.
$pdf_mode = 4;
$lualatex = 'lualatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
# aux files go to build/, the PDF stays next to the source
$aux_dir = 'build';
$out_dir = '.';
# use the theme from this repo (prepended, so it wins over an installed copy)
ensure_path('TEXINPUTS', '../');
