d<-read.csv("data/M82_L1.csv")
stopifnot(nrow(d)==2, setequal(d$arm,c("program","control")),
          all(d$n==6), all(d$improved==ifelse(d$arm=="program",3,1)))
risk<-setNames(d$improved/d$n,d$arm)
rd<-risk[["program"]]-risk[["control"]]
stopifnot(abs(rd-1/3)<1e-12)
print(risk)
print(rd)
