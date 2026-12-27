source("r/M39_workshop.R")
a <- read.csv("data/M39_risk.csv")
stopifnot(identical(as.character(a$group),c("A","B")),all(a$events>0 & a$events<a$total))
r <- a$events/a$total
none <- a$total-a$events
print(cbind(a,none,r,odds=a$events/none))
rd <- r[1]-r[2]
rr <- r[1]/r[2]
or <- a$events[1]*none[2]/(none[1]*a$events[2])
print(c(rd=rd,points=100*rd,rr=rr,relative_drop=100*(1-rr),OR=or,
        odds_drop=100*(1-or),arr=-rd,NNT=1/(-rd),reverse_rr=1/rr,reverse_or=1/or))
stopifnot(abs(or-rr*(1-r[2])/(1-r[1]))<1e-12)
f <- read.csv("data/M39_followup.csv")
with(f,{
  print(data.frame(group,mean_time=person_years/eligible,per_year=events/person_years,
                   prevalence_pct=100*existing/census))
  print(c(rate_ratio=(events[1]/person_years[1])/(events[2]/person_years[2]),
          risk_ratio=(events[1]/eligible[1])/(events[2]/eligible[2])))
})
s <- read.csv("data/M39_standard.csv")
for (g in unique(s$group)) {
  z <- subset(s,group==g)
  w <- z$standard_population/sum(z$standard_population)
  risk <- z$events/z$population
  std <- risk*z$standard_population
  expected <- z$population*z$reference_risk
  print(data.frame(z,w,risk,std,expected))
  print(c(total=sum(z$population),observed=sum(z$events),older=z$population[2]/sum(z$population),
          crude=sum(z$events)/sum(z$population),standard=sum(z$standard_population),
          standardized_count=sum(std),direct=sum(w*risk),expected=sum(expected),
          ratio=sum(z$events)/sum(expected)))
}
print(c(crude_diff=30/200-32/200,direct_diff=direct[1]-direct[2]))
