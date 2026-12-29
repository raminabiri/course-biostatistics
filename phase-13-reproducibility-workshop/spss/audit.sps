* Run from phase root; adjust absolute FILE path if needed.
GET DATA /TYPE=TXT /FILE='data/clean_patients.csv'
 /DELCASE=LINE /DELIMITERS="," /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=patient_id A5 cohort A12 arm F1.0 age F3.0 score F5.2 outcome F1.0.
DATASET NAME phase13.
VALUE LABELS arm 0 'Control' 1 'Intervention'.
FREQUENCIES VARIABLES=arm cohort outcome.
CROSSTABS /TABLES=arm BY outcome /CELLS=COUNT ROW.
EXECUTE.
