source("r/M74_L1.R")
print(d)
for(k in c(4,6,8)) print(c(k=k,min=mean(d$lower>k|(d$lower==k&d$kind=="interval")),max=mean(d$upper>k)))
