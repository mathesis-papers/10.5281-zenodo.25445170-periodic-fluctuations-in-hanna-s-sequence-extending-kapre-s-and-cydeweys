Periodic fluctuations in Hanna’s sequence
Haobo Ma and Wenlin Zhang, CC BY 4.0

Build note.tex with Tectonic 0.17.0 using tectonic note.tex or run
pdflatex note.tex twice. The bibliography is included in note.tex.

HannaA092687.result proves the root limit for the recurrence in (1).
https://github.com/the-omega-institute/trureturing/blob/95d1e66a364e2e6ef9939fa0834f5b240fb009af/D5/S3/Analytic/Asymptotics/HannaA092687.lean#L153
The periodic factors and quantitative estimates are proved in the text.

Download https://oeis.org/A092687/b092687.txt and run
python3 verify.py b092687.txt with Python 3.8 or later.
The script compares triangle rows, the binomial recurrence and the
hyperbinary formula with entries 0 through 850 using exact integers.
It also checks the weight and row-sum identities on this finite range.
The limits follow from the proofs in the note.
