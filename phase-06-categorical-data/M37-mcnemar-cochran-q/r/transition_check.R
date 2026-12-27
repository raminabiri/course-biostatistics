source("r/M37_workshop.R")
print(addmargins(tab))
binary <- with(d,table(before==2,after==2))
print(binary)
n <- up+down
print(c(before=mean(d$before==2),after=mean(d$after==2),change=(up-down)/nrow(d),
        discordant=n,tail=pbinom(min(up,down),n,.5),approx=(up-down)^2/n,
        corrected=unname(mcnemar.test(binary)$statistic)))
parts <- ((tab-t(tab))^2/(tab+t(tab)))[upper.tri(tab)]
print(parts)
print(v)
print(delta)
print(solve(v[1:2,1:2],delta))
stopifnot(abs(sum(parts)-bowker$statistic)<1e-10,abs(2*pbinom(min(up,down),n,.5)-exact)<1e-10)
r <- rowSums(x)
s <- colSums(x)
print(table(r))
print(table(apply(x,1,paste,collapse="")))
num <- k*(k-1)*sum((s-mean(s))^2)
den <- sum(r*(k-r))
print(c(total=total,center=mean(s),num=num,den=den,Q=num/den,df=k-1))
print(colMeans(x))
stopifnot(abs(q-num/den)<1e-10)
for(j in combn(k,2,simplify=FALSE)){
 y <- x[,j]
 diff <- y[,2]-y[,1]
 q2 <- 2*sum((colSums(y)-mean(colSums(y)))^2)/sum(rowSums(y)*(2-rowSums(y)))
 print(c(j,up=sum(diff>0),down=sum(diff<0),Q2=q2))
 stopifnot(abs(q2-sum(diff)^2/sum(diff^2))<1e-10)
}
