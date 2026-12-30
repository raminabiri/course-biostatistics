* Set working directory to practical-fa.
GET DATA /TYPE=TXT /FILE='../data/P02.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=id F3.0 exposure F1.0 age F3.0 time F3.0 event F1.0.
DATASET NAME cohort.
AGGREGATE /OUTFILE=* MODE=ADDVARIABLES /BREAK=exposure /events=SUM(event) /py=SUM(time).
COMPUTE rate100=100*events/py.
KM time BY exposure /STATUS=event(1) /PRINT TABLE /TEST LOGRANK /PLOT SURVIVAL.
