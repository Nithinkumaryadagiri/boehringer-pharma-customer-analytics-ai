def segment_customers(rows):
    out=[]
    for r in rows:
        score=r["engagement"]*0.6+r["prescription_trend"]*0.4
        out.append({**r,"segment":"high" if score>=70 else "medium" if score>=40 else "low","score":round(score,1)})
    return out
def kpi_summary(rows):
    return {"customers":len(rows),"avg_engagement":round(sum(r["engagement"] for r in rows)/len(rows),1),"high_segment":sum(r["segment"]=="high" for r in rows)}
def agent_answer(question,rows):
    if "high" in question.lower(): return {"answer":f"{kpi_summary(rows)['high_segment']} high segment customers","needs_review":True,"sources":["crm_mart"]}
    return {"answer":"Use KPI definitions table before answering","needs_review":True,"sources":["kpi_governance"]}
def demo():
    rows=segment_customers([{"id":"hcp1","engagement":90,"prescription_trend":80},{"id":"hcp2","engagement":30,"prescription_trend":20}])
    print(rows); print(kpi_summary(rows)); print(agent_answer("high segment?",rows))
if __name__=="__main__": demo()
