* Set working directory to practical-batch-02 before execution.
GET DATA /TYPE=TXT /FILE='diagnostic.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=reference F1.0 index A13 n F3.0.
WEIGHT BY n.
CROSSTABS /TABLES=reference BY index /CELLS=COUNT ROW.
TEMPORARY.
SELECT IF index NE 'indeterminate'.
CROSSTABS /TABLES=reference BY index /CELLS=COUNT ROW COLUMN.
WEIGHT OFF.
GET DATA /TYPE=TXT /FILE='review.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=study A10 event_t F4.0 n_t F4.0 event_c F4.0 n_c F4.0.
COMPUTE y=LN((event_t/n_t)/(event_c/n_c)).
COMPUTE v=1/event_t-1/n_t+1/event_c-1/n_c.
COMPUTE w=1/v.
COMPUTE wy=w*y.
AGGREGATE /OUTFILE=* MODE=ADDVARIABLES /BREAK= /sw=SUM(w) /swy=SUM(wy).
COMPUTE mu=swy/sw.
COMPUTE rr=EXP(mu).
COMPUTE lo=EXP(mu-1.959964/SQRT(sw)).
COMPUTE hi=EXP(mu+1.959964/SQRT(sw)).
LIST study y v w rr lo hi.
GET DATA /TYPE=TXT /FILE='predictions.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=id A3 site A1 observed F1.0 predicted F4.2.
COMPUTE brier=(observed-predicted)**2.
COMPUTE decision=(predicted GE .5).
DESCRIPTIVES VARIABLES=brier predicted observed.
CROSSTABS /TABLES=observed BY decision /CELLS=COUNT ROW.
* In SPSS versions with ROC CURVE, set test variable predicted, state observed=1, higher values positive.
