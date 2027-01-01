(function(){
const root = document.getElementById("qud-journal");
if(!root || root.dataset.ready) return;
root.dataset.ready = "1";
const $=s=>root.querySelector(s), all=s=>Array.from(root.querySelectorAll(s));
const route=$(".qroute"), atlas=$(".qguide"), cards=all(".qcard"), tools=$(".qcontrols"), category=$("select"), filter=$("input"), count=$("output"), dlg=$("dialog");
const viewerImage = new Image();
viewerImage.className="qbig";
viewerImage.decoding="async";
$(".qphoto").append(viewerImage);
const normal=s=>s.normalize("NFD").replace(/[\u0300-\u036f’']/g,"").toLowerCase();
const byId=new Map(cards.map(c=>[c.dataset.id,c]));
const journal=all(".qscene .qopen");
const inText = new Map(journal.map(e=>[e.dataset.id,e]));
const names=new Map(cards.map(c=>[c.dataset.id,normal(c.innerText+' '+c.textContent+' '+c.querySelector("img").alt)]));
tools.hidden=false;
function find(){
 const s=normal(filter.value.trim()), mode=category.value;
 let n=0;
 cards.forEach(c=>{let key=c.dataset.id;let show=(mode==="*"||mode===key[0]||(mode==="last"&&c.classList.contains("qlast"))||(mode==="story"&&inText.has(key)))&&names.get(key).includes(s);
 c.hidden=!show;if(show)n++});
 count.textContent=n===0?"No matching pictures":n===1?"1 picture":n+" pictures";
}
category.addEventListener("change",find);
filter.addEventListener("input",find);
find();
route.addEventListener("click",e=>{if(e.target.closest("a"))route.open=false});
$(".qjump").addEventListener("click",()=>{atlas.open=true;route.open=false});
if(location.hash==="#qud-field")atlas.open=true;
document.addEventListener("click",e=>{if(!route.contains(e.target))route.open=false});
let series=[],pos=0;
function slide(n){
 pos=(n+series.length)%series.length;
 const key=series[pos], card=byId.get(key), ref=(inText.get(key)||card.querySelector(".qopen")), pic=ref.querySelector("img"), big=$(".qbig");
 big.src=ref.dataset.full||pic.src;
 big.alt=pic.alt;
 $(".qbar span").textContent=(pos+1)+" / "+series.length;
 $(".qinfo .qt").textContent=card.querySelector(".qt").textContent;
 $(".qinfo h3").textContent=card.querySelector("summary").textContent;
 $(".qinfo .qbody").replaceChildren(...Array.from(card.querySelector(".qbody").children,x=>x.cloneNode(true)));
 if(ref.dataset.full){
   let a=document.createElement("a");a.href=ref.dataset.full;a.textContent="Open full-size photograph";a.target="_blank";a.rel="noopener";a.className="qrefs";$(".qinfo .qbody").append(a)
 }
 dlg.scrollTop=0;
}
root.addEventListener("click",e=>{
 const a=e.target.closest(".qopen");
 if(!a||!dlg.showModal||e.ctrlKey||e.metaKey||e.shiftKey)return;
 e.preventDefault();
 series=(a.closest(".qcard")?cards.filter(c=>!c.hidden):journal).map(c=>c.dataset.id);
 slide(series.indexOf(a.dataset.id));dlg.showModal();$(".qclose").focus();
});
dlg.addEventListener("keydown",e=>{
 if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();slide(pos+(e.key==="ArrowRight"?1:-1))}
});
$(".qprev").onclick=()=>slide(pos-1);
$(".qnext").onclick=()=>slide(pos+1);
$(".qclose").onclick=()=>dlg.close();
dlg.addEventListener("click",e=>{if(e.target===dlg){let b=dlg.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dlg.close()}});
})();
