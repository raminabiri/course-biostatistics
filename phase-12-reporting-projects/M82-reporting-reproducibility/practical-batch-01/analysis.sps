* Set working directory to practical-batch-01 before execution.
GET DATA /TYPE=TXT /FILE='trial.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=id A3 arm F1.0 received F1.0 day28 F1.0 age F3.0 adverse F1.0.
DATASET NAME trial.
COMPUTE missing28=MISSING(day28).
COMPUTE crossover=(arm NE received).
EXECUTE.
CROSSTABS /TABLES=arm BY day28 /STATISTICS=CHISQ RISK /CELLS=COUNT ROW.
CROSSTABS /TABLES=arm BY missing28 /CELLS=COUNT ROW.
CROSSTABS /TABLES=arm BY crossover /CELLS=COUNT ROW.
CROSSTABS /TABLES=arm BY adverse /CELLS=COUNT ROW.
* Fisher availability depends on installation; cross-check table orientation.
GET DATA /TYPE=TXT /FILE='cohort.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=age_stratum A5 exposed F1.0 n F3.0 events F3.0.
DATASET NAME cohort.
COMPUTE risk=events/n.
COMPUTE w=.6.
IF(age_stratum="old") w=.4.
COMPUTE wrisk=w*risk.
AGGREGATE /OUTFILE=* /BREAK=exposed /Ntotal=SUM(n) /Etotal=SUM(events) /std=SUM(wrisk).
COMPUTE crude=Etotal/Ntotal.
LIST exposed Ntotal Etotal crude std.
