function annualSeries(stock) {
  return Object.keys(stock.metrics.Revenue).sort().map(end => {
    const values = Object.fromEntries(Object.entries(stock.metrics).map(([key, entries]) => [key, entries[end]?.val ?? null]));
    const operating = values["Operating cash flow"], capex = values["Capital expenditures"];
    return {...values, end, fcf: operating !== null && capex !== null ? operating - capex : null};
  });
}
function classify(history) {
  const a = history.at(-1), b = history.at(-2);
  if (!a || !b || !b.Revenue || !a.Revenue || a["Operating income"] == null ||
      Math.abs((Date.parse(a.end)-Date.parse(b.end))/86400000-365)>25) return {name:"Insufficient history",growth:null};
  const growth = a.Revenue/b.Revenue-1;
  let name;
  if (growth < 0 && a["Operating income"] < (b["Operating income"] ?? -Infinity)) name="5 · Decline";
  else if (a["Operating income"] <= 0) name=growth>=0.2?"2 · Hyper Growth":"1 · Startup";
  else if (growth<0.15 && (a["Dividends paid"]>0 || a.Buybacks>0)) name="4 · Capital Return";
  else name="3 · Operating Leverage";
  return {name,growth};
}
function fairValue(cash,shares,growth,discount,years,multiple) {
  if (![cash,shares,growth,discount,years,multiple].every(Number.isFinite) || cash<=0 || shares<=0 || growth<=-1 || discount<0 || years<1 || multiple<0) return null;
  let value=0, flow=cash;
  for(let year=1;year<=years;year++){flow*=1+growth;value+=flow/(1+discount)**year;}
  return (value+flow*multiple/(1+discount)**years)/shares;
}
function impliedGrowth(price,cash,shares,discount,years,multiple){
  let lo=-0.95,hi=1;
  const model=g=>fairValue(cash,shares,g,discount,years,multiple);
  if(!(price>0)||model(lo)==null||price<model(lo)||price>model(hi))return null;
  for(let i=0;i<60;i++){const mid=(lo+hi)/2;if(model(mid)<price)lo=mid;else hi=mid;}
  return (lo+hi)/2;
}
