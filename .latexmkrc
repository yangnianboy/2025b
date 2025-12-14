$out_dir = 'build';
$aux_dir = 'build';

# 强制所有输出文件到 build 目录
$emulate_aux = 1;

$pdf_mode = 5;
$xelatex = 'xelatex -synctex=1 -interaction=nonstopmode -output-directory=build %O %S';

# 清理时也清理 synctex 文件
$clean_ext = 'synctex.gz synctex.gz(busy) run.xml tex.bak bbl bcf fdb_latexmk run tdo %R-blx.bib';