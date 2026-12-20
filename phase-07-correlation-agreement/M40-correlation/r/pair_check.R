source("r/M40_workshop.R")
x <- a$marker_x
y <- a$marker_y
n <- length(x)
dx <- x-mean(x)
dy <- y-mean(y)
print(head(data.frame(id=a$id,x,y,dx,dy,product=dx*dy,rx=rank(x),ry=rank(y)),4))
r <- sum(dx*dy)/sqrt(sum(dx^2)*sum(dy^2))
tval <- r*sqrt((n-2)/(1-r^2))
print(c(mx=mean(x),my=mean(y),xx=sum(dx^2),yy=sum(dy^2),xy=sum(dx*dy),r=r,t=tval,df=n-2))
print(two$conf.int)
loo <- sapply(seq_along(x),function(i) cor(x[-i],y[-i]))
print(c(minimum=min(loo),omit_min=which.min(loo),maximum=max(loo),omit_max=which.max(loo)))
p <- combn(n,2)
u <- sign(x[p[1,]]-x[p[2,]])
v <- sign(y[p[1,]]-y[p[2,]])
C <- sum(u*v>0)
D <- sum(u*v<0)
tau <- (C-D)/sqrt(sum(u!=0)*sum(v!=0))
print(c(pairs=length(u),C=C,D=D,tie_x=sum(!u),tie_y=sum(!v),both=sum(!u & !v),
        numerator=C-D,free_x=sum(u!=0),free_y=sum(v!=0),tau=tau,rho=cor(rank(x),rank(y))))
print(c(squared_pearson=cor(x^2,y),squared_spearman=cor(x^2,y,method="spearman")))
stopifnot(all(x>0),abs(tau-cor(x,y,method="kendall"))<1e-10,
          abs(tval-two$statistic)<1e-10,abs(r-r1)<1e-10)
fisher <- function(r) log((1+r)/(1-r))/2
var_a <- 1/(nrow(a)-3)
var_b <- 1/(nrow(b)-3)
se <- sqrt(var_a+var_b)
delta <- fisher(r1)-fisher(r2)
ci <- delta+c(-1,1)*qnorm(.975)*se
print(c(nA=nrow(a),nB=nrow(b),raw=r1-r2,zA=fisher(r1),zB=fisher(r2),var_a=var_a,
        var_b=var_b,se=se,delta=delta,z=delta/se,level=.95,lower=ci[1],upper=ci[2]))
stopifnot(abs(delta/se-z)<1e-10)
