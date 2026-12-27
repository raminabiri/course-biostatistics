source("r/M60_L1.R")
print(d)
prior <- (tp+fn)/sum(d$count)
for(p in c(prior,.1)){
  odds <- p/(1-p)
  post <- odds*c(out["LRplus"],out["LRminus"])
  print(c(prevalence=p,odds=odds,setNames(post,c("odds_pos","odds_neg")),setNames(post/(1+post),c("prob_pos","prob_neg"))))
}
source("r/M60_L2.R")
stopifnot(!anyDuplicated(d$id),!anyNA(d))
print(d)
print(cbind(a$p,b$p,b$p-a$p))
print(cbind(a$n,b$n,b$n-a$n))
print(c(delta=b$auc-a$auc,se=sqrt(v),var_cases=var(b$p-a$p)/length(a$p),
        var_controls=var(b$n-a$n)/length(a$n)))
for(score in list(d$score_a,d$score_b)){
  cuts <- sort(unique(c(Inf,score,.6)),decreasing=TRUE)
  tpr <- sapply(cuts,function(t) mean(score[d$reference==1]>=t))
  fpr <- sapply(cuts,function(t) mean(score[d$reference==0]>=t))
  print(data.frame(cuts,tpr,fpr,J=tpr-fpr))
  area <- sum(diff(fpr)*(head(tpr,-1)+tail(tpr,-1))/2)
  pairs <- outer(score[d$reference==1],score[d$reference==0],"-")
  print(c(area=area,win=sum(pairs>0),ties=sum(pairs==0),pairs=length(pairs)))
  stopifnot(abs(area-place(score)$auc)<1e-10)
}
source("r/M60_L3.R")
transition <- with(d,(score_b>=.6)-(score_a>=.6))
print(table(d$reference,transition))
print(aggregate(cbind(score_a,score_b)~reference,d,mean))
sep <- function(x) diff(tapply(x,d$reference,mean))
print(c(A=sep(d$score_a),B=sep(d$score_b)))
stopifnot(abs(sep(d$score_b)-sep(d$score_a)-out["IDI"])<1e-10)
print(aggregate(list(change=d$score_b-d$score_a),list(reference=d$reference),mean))
for (op in list(`>=`,`>`)){
 change <- with(d,op(score_b,.6)-op(score_a,.6))
 print(c(threshold=.6,positive=mean(change[d$reference==1]),
         negative=-mean(change[d$reference==0]),NRI=gap(change),moved=mean(change!=0)))
}
