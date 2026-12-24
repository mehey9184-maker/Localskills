type Session={uid:string,shopId:string,role:'owner'|'staff'};
type Request={session:Session,query:Record<string,string>,body:Record<string,unknown>,params:Record<string,string>};
declare const db:{orders:{find:(where:object)=>Promise<unknown>,update:(where:object,value:object)=>Promise<unknown>}, exports:{create:(where:object)=>Promise<unknown>}};
export async function listOrders(req:Request){
 return db.orders.find({shopId:req.query.shopId||req.session.shopId});
}
export async function listOwnOrders(req:Request){
 return db.orders.find({shopId:req.session.shopId,customerId:req.session.uid});
}
export async function markPrepared(req:Request){
 return db.orders.update({id:req.params.orderId,shopId:req.session.shopId},{status:'preparing',...req.body});
}
export async function exportOrder(req:Request){
 if(req.body.role!=='owner')throw Error('not permitted');
 return db.exports.create({shopId:req.session.shopId,requestedBy:req.session.uid});
}
