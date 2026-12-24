declare function htmlText(value:string):string;
export function printTitle(value:string,frame:HTMLIFrameElement){
 frame.contentDocument?.write('<p>'+value+'</p>');
}
export function showTitle(value:string,node:HTMLElement){
 node.innerHTML='<p>'+htmlText(value)+'</p>';
}
export function pendingOrders(uid:string,storage:Storage){
 return JSON.parse(storage.getItem('orders')||'[]');
}
export function savePendingOrders(uid:string,rows:unknown[],storage:Storage){
 storage.setItem('orders',JSON.stringify(rows));
}
