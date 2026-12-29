# Run from phase-13-reproducibility-workshop; base R, without extra packages
x <- read.csv("data/clean_patients.csv",na.strings=c("","NA"))
stopifnot(nrow(x)==240, anyDuplicated(x$patient_id)==0L, sum(is.na(x$outcome))==12)
p <- read.csv("data/teaching_publication.csv")
risk <- setNames(p$events/p$denominator,p$arm)
rd <- unname(risk["intervention"]-risk["control"])
stopifnot(isTRUE(all.equal(rd,.12)))
cat("Risk difference in synthetic publication:",rd,"\n")
print(aggregate(outcome~arm,data=x,FUN=function(z)c(events=sum(z),n=length(z),risk=mean(z))))
