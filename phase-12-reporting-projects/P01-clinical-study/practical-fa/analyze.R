# Run inside the project practical folder
d<-read.csv("../data/P01.csv")
stopifnot(nrow(d)==40,!anyDuplicated(d$id),!anyNA(d),all(d$mobility_issue %in% 0:1),all(d$delayed %in% 0:1))
d$age_per10<-(d$age-65)/10
print(with(d,table(mobility_issue,delayed)))
print(fisher.test(with(d,table(mobility_issue,delayed))))
m<-glm(delayed~mobility_issue+age_per10,family=binomial(),data=d)
print(summary(m))
b<-coef(m); s<-sqrt(diag(vcov(m)))
print(exp(cbind(OR=b,lo=b-qnorm(.975)*s,hi=b+qnorm(.975)*s)))
p<-sapply(0:1,function(k)mean(predict(m,newdata=transform(d,mobility_issue=k),type="response")))
print(c(p,RD=p[2]-p[1],RR=p[2]/p[1]))
