"""ARA 1894 Wine Region Trip Planner — core (stdlib only).
Designated-driver rotation: the driver of each leg never tastes at the
stop they drove to. Never drink and drive."""
def demo_data():
    return {"drivers":["Ana","Bruno","Carla"],"start_time":"10:00","stops":[
      {"name":"Casa Aurora Vineyards","drive_min":35,"tasting":45,"minutes":60},
      {"name":"Quinta do Vale","drive_min":25,"tasting":38,"minutes":50},
      {"name":"Adega Serra Roxa","drive_min":40,"tasting":52,"minutes":70},
      {"name":"Vinhedo Lago Azul","drive_min":20,"tasting":30,"minutes":45}]}
def _mins(t):
    h,m=(int(x) for x in str(t).split(":")); return h*60+m
def _hhmm(v): return f"{v//60:02d}:{v%60:02d}"
def plan(data):
    drivers=list(data.get("drivers") or []); stops=data.get("stops") or []
    if not drivers: raise ValueError("at least one designated driver is required")
    if not stops: raise ValueError("no stops")
    clock=_mins(data.get("start_time","10:00")); items=[]; total_drive=0; total_cost=0.0
    tastings={d:0 for d in drivers}
    for i,s in enumerate(stops):
        driver=drivers[i%len(drivers)]
        drive=int(s["drive_min"]); stay=int(s["minutes"]); price=float(s["tasting"])
        if drive<0 or stay<=0 or price<0: raise ValueError("invalid stop: "+str(s.get("name")))
        arrive=clock+drive; depart=arrive+stay; total_drive+=drive
        tasters=[d for d in drivers if d!=driver]
        for d in tasters: tastings[d]+=1
        cost=price*len(tasters); total_cost+=cost
        items.append({"name":s["name"],"sub":f"arrive {_hhmm(arrive)} · driver {driver} (no tasting) · depart {_hhmm(depart)}",
          "cost":round(price,2),"metric":drive,"badge":f"driver: {driver}",
          "driver":driver,"tasters":tasters,"arrive":_hhmm(arrive),"depart":_hhmm(depart),
          "stop_cost":round(cost,2)})
        clock=depart
    warnings=[]
    if len(drivers)==1: warnings.append("single driver: "+drivers[0]+" never tastes — rotate or hire a driver")
    if total_drive>240: warnings.append(f"long driving day: {total_drive} min behind the wheel")
    if clock>20*60: warnings.append("late finish at "+_hhmm(clock)+" — consider fewer stops")
    return {"items":items,"drivers":drivers,"total_drive_min":total_drive,
      "total_tasting_cost":round(total_cost,2),"finish":_hhmm(clock),
      "tastings_per_person":tastings,"warnings":warnings}
def chart_svg(result):
    items=result["items"]; mx=max(x["metric"] for x in items) or 1; rows=[]
    for i,x in enumerate(items):
        y=70+i*64; w=520*x["metric"]/mx
        rows.append(f'<text x="24" y="{y+22}" fill="#e8eef7" font-size="17">{x["name"]}</text>'
          f'<rect x="24" y="{y+30}" width="{w:.2f}" height="20" rx="9" fill="#c084fc"/>'
          f'<text x="{34+w:.2f}" y="{y+46}" fill="#f472b6" font-size="16">{x["metric"]} min</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360">'
      '<rect width="760" height="360" fill="#0d1424"/>'
      '<text x="24" y="40" fill="#ffffff" font-size="23" font-weight="bold">ARA 1894 · drive minutes per leg</text>'
      +"".join(rows)+"</svg>\n")
def show(result,lang="en"):
    titles={"en":"ARA 1894 — Wine Region Trip Planner (demo, 2026-12-18)",
      "pt":"ARA 1894 — Planejador de Região Vinícola (demo, 2026-12-18)",
      "es":"ARA 1894 — Planificador de Región Vinícola (demo, 2026-12-18)"}
    lines=[titles.get(lang,titles["en"])]
    for x in result["items"]:
        lines.append(f"- {x['arrive']} {x['name']:<24} driver {x['driver']:<6} tasters {', '.join(x['tasters']) or 'none'} · stop cost {x['stop_cost']:.2f} · depart {x['depart']}")
    for w in result["warnings"]: lines.append("! "+w)
    lines.append(f"{len(result['items'])} stops · drive {result['total_drive_min']} min · tasting total {result['total_tasting_cost']:.2f} · finish {result['finish']} · driver never tastes")
    return "\n".join(lines)
