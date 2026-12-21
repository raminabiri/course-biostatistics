d <- read.csv("data/M64_response.csv")
k <- d$responded
n <- d$total
for (s in c(d$prior_a,1,10)) {
  a <- s+k
  b <- s+n-k
  prior <- choose(n,k)*beta(a,b)/beta(s,s)
  bf <- prior/dbinom(k,n,.5)
  print(c(s=s,mean=a/(a+b),above=pbeta(.5,a,b,lower.tail=FALSE),
          both=beta(a+2,b)/beta(a,b),plug=(a/(a+b))^2,
          marginal=prior,bf=bf,posterior=bf/(1+bf),odds2=2*bf/(1+2*bf)))
  j <- 0:n
  masses <- choose(n,j)*beta(a+j,b+n-j)/beta(a,b)
  print(c(seven=masses[k+1],atleast=sum(masses[j>=k])))
  stopifnot(abs(sum(masses)-1)<1e-10)
}
# Synthetic paired changes from r/L02.md
y <- c(1,2,3,1,2,3)
m <- length(y)
t <- mean(y)*sqrt(m)/sd(y)
print(c(y,mean=mean(y),sd=sd(y),t=t,df=m-1))
for (r in c(.5,1,2)) {
  # Under a normal prior on standardized effect, t is a scaled central t
  scale <- sqrt(1+m*r^2)
  bf <- dt(t/scale,m-1)/scale/dt(t,m-1)
  print(c(r=r,scale=scale,bf=bf))
}
# Normal regression, intercept only, known standard deviation in this scenario
sigma <- 1
tau <- 1
v <- 1/(1/tau^2+m/sigma^2)
mu <- v*sum(y)/sigma^2
print(c(sigma=sigma,tau=tau,mu=mu,sd=sqrt(v),above=pnorm(1,mu,sqrt(v),lower.tail=FALSE),
        future=pnorm(1,mu,sqrt(v+sigma^2),lower.tail=FALSE)))
stopifnot(abs(mu-12/7)<1e-10)
