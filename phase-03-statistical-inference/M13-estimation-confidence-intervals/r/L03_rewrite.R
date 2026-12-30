d <- read.csv("data/measurements.csv")
a <- d$value[d$group=="A"]; b <- d$value[d$group=="B"]
w <- t.test(a,b,var.equal=FALSE)
print(w)
stopifnot(abs(unname(w$parameter)-42.9988358556461)<1e-8)
z <- read.csv("data/L03_paired.csv")
delta <- z$before-z$after
t <- t.test(z$before,z$after,paired=TRUE)
print(t); print(mean(delta)/sd(delta))
stopifnot(isTRUE(all.equal(as.numeric(t$conf.int),as.numeric(t.test(delta)$conf.int))))
k <- read.csv("data/L03_binary.csv")
p <- k$positive/k$total
ci <- lapply(1:2,function(i) prop.test(k$positive[i],k$total[i],correct=FALSE)$conf.int)
rd <- p[1]-p[2]
newcombe <- c(rd-sqrt((p[1]-ci[[1]][1])^2+(ci[[2]][2]-p[2])^2),rd+sqrt((ci[[1]][2]-p[1])^2+(p[2]-ci[[2]][1])^2))
print(c(rd=rd,lo=newcombe[1],hi=newcombe[2]))
stopifnot(max(abs(newcombe-c(-.020249362153,.216734354018)))<1e-8)
print(fisher.test(cbind(k$positive,k$total-k$positive)))
