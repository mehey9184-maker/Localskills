/** Read-only visual metadata. No text, private fields, URLs, credentials, SVG paths or asset downloads. */
function collectDesignEvidence(doc = document) {
  const visible = element => {
    const r=element.getBoundingClientRect(),s=getComputedStyle(element);
    return r.width>0&&r.height>0&&s.visibility!=="hidden"&&s.display!=="none";
  };
  const rounded = value=>Math.round(value*100)/100;
  const meta = el=>{
    const s=getComputedStyle(el),r=el.getBoundingClientRect();
    return {role:el.tagName.toLowerCase(),fontFamily:s.fontFamily,fontSize:s.fontSize,fontWeight:s.fontWeight,lineHeight:s.lineHeight,letterSpacing:s.letterSpacing,color:s.color,background:s.backgroundColor,radius:s.borderRadius,padding:s.padding,gap:s.gap,shadow:s.boxShadow,width:rounded(r.width),height:rounded(r.height)};
  };
  const distinct=(items,max=12)=>Array.from(new Map(items.map(x=>[JSON.stringify(x),x])).values()).slice(0,max);
  const group=selector=>distinct(Array.from(doc.querySelectorAll(selector)).filter(visible).slice(0,100).map(meta));
  return {viewport:{width:doc.documentElement.clientWidth,height:doc.documentElement.clientHeight},body:meta(doc.body),headings:group("h1,h2,h3"),bodyText:group("p,[role=status]"),controls:group("button,[role=button],input,textarea,select"),icons:distinct(Array.from(doc.querySelectorAll("button svg,a svg,[role=button] svg")).filter(visible).slice(0,100).map(el=>{const s=getComputedStyle(el),r=el.getBoundingClientRect();return {width:rounded(r.width),height:rounded(r.height),viewBox:el.getAttribute("viewBox"),strokeWidth:el.getAttribute("stroke-width")||s.strokeWidth,fill:s.fill,stroke:s.stroke}}))};
}
