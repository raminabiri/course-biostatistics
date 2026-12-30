* Set working directory to project practical folder.
GET DATA /TYPE=TXT /FILE='../data/P01.csv' /DELCASE=LINE /DELIMITERS=","
 /ARRANGEMENT=DELIMITED /FIRSTCASE=2
 /VARIABLES=id F3.0 mobility_issue F1.0 age F3.0 delayed F1.0.
COMPUTE age_per10=(age-65)/10.
COMPUTE age65=(age GE 65).
EXECUTE.
CROSSTABS /TABLES=mobility_issue BY delayed /STATISTICS=CHISQ RISK /CELLS=COUNT ROW.
CROSSTABS /TABLES=mobility_issue BY delayed BY age65 /CELLS=COUNT ROW.
LOGISTIC REGRESSION VARIABLES delayed /METHOD=ENTER mobility_issue age_per10 /PRINT=CI(95).
