d<-read.csv("data/M81_L2.csv")
train<-subset(d,center=="A")
test<-subset(d,center=="B")
fit<-glm(event~age+visits,family=binomial(),data=train)
p<-predict(fit,newdata=test,type="response")
base<-mean(train$event)
ref <- read.csv("data/M81_reference_predictions.csv")
idx <- match(test$id, ref$id)
stopifnot(!anyDuplicated(d$id), nrow(ref)==60, !anyDuplicated(ref$id),
          length(p)==60, !anyNA(idx), sum(train$event)==17, sum(test$event)==27,
          all(test$event==ref$event[idx]), max(abs(p-ref$predicted[idx]))<1e-6,
          abs(mean((p-test$event)^2)-.24764537)<1e-7)
print(c(train_rate=base,test_rate=mean(test$event),predicted=mean(p),
        baseline_brier=mean((base-test$event)^2),model_brier=mean((p-test$event)^2)))
write.csv(data.frame(id=test$id,event=test$event,predicted=p),"predictions_R.csv",row.names=FALSE)
