source("r/M12_module.R")
print(cbind(grid(2),two))
print(table(four))
print(c(center=mean(two),var=pop_sd(two)^2,sd=pop_sd(two),sample_sd=sd(two)))
n <- c(1,5,30,100)
se <- 10/sqrt(n)
p <- pgamma(12,shape=n,rate=.1*n,lower.tail=FALSE)
z <- (12-10)/se
print(data.frame(n,se,skew=2/sqrt(n),p,z,normal=pnorm(z,lower.tail=FALSE),
  middle=pgamma(12,n,rate=.1*n)-pgamma(8,n,rate=.1*n),
  mass_std=pgamma(10+se,n,rate=.1*n)-pgamma(10-se,n,rate=.1*n)))
print(c(n=25,sd=10,se=10/sqrt(25),n2=100,se2=10/sqrt(100)))
print(c(independent=10/sqrt(25),rho=.2,correlated=10*sqrt((1+24*.2)/25)))
stopifnot(all(diff(se)<0),all(diff(p)<0))
