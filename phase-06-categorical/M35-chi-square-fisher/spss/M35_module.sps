* Run from the M35 module or edit the CSV path below.
GET DATA /TYPE=TXT /FILE='data/M35_practice.csv'
 /DELCASE=LINE /DELIMITERS=',' /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=id F3.0 group A1 response A7.
RECODE group ('A'=1) ('B'=2) ('C'=3) INTO grp.
RECODE response ('yes'=1) ('partial'=2) ('no'=3) INTO resp.
RECODE resp (1=1) (2 3=2) INTO complete.
VALUE LABELS grp 1 'A' 2 'B' 3 'C'
 /resp 1 'yes' 2 'partial' 3 'no' /complete 1 'yes' 2 'other'.
TEMPORARY.
SELECT IF grp<=2.
CROSSTABS /TABLES=grp BY complete /STATISTICS=CHISQ RISK
 /CELLS=COUNT EXPECTED ROW COLUMN.
CROSSTABS /TABLES=grp BY resp /STATISTICS=CHISQ PHI
 /CELLS=COUNT EXPECTED ROW ASRESID.

* Reproduce the two-sided probability-ordering definition directly.
SELECT IF grp<=2.
COMPUTE all_rows=1.
COMPUTE in_a=(grp=1).
COMPUTE yes=(complete=1).
COMPUTE yes_a=in_a*yes.
AGGREGATE /OUTFILE=* /BREAK=all_rows
 /total_n=N /row_a=SUM(in_a) /all_yes=SUM(yes) /observed_yes_a=SUM(yes_a).
COMPUTE lower=MAX(0,row_a+all_yes-total_n).
COMPUTE upper=MIN(row_a,all_yes).
COMPUTE observed_weight=1.
COMPUTE weight=1.
COMPUTE total_weight=0.
COMPUTE extreme_weight=0.
PRESERVE.
SET MXLOOPS=1000.
DO IF observed_yes_a>lower.
 LOOP #i=lower TO observed_yes_a-1.
  COMPUTE observed_weight=observed_weight*(all_yes-#i)/(#i+1)*
    (row_a-#i)/(total_n-all_yes-row_a+#i+1).
 END LOOP.
END IF.
LOOP #i=lower TO upper.
 COMPUTE total_weight=total_weight+weight.
 IF (weight<=observed_weight*(1+1E-12)) extreme_weight=extreme_weight+weight.
 COMPUTE weight=weight*(all_yes-#i)/(#i+1)*(row_a-#i)/(total_n-all_yes-row_a+#i+1).
END LOOP.
RESTORE.
COMPUTE fisher_ordered=extreme_weight/total_weight.
FORMATS fisher_ordered (F12.8).
LIST fisher_ordered.
