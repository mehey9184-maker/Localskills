declare let enabled:boolean;
declare function schedule():Promise<string>;
declare function storeSchedule(id:string):void;
declare function revokeSchedule():void;
export async function optIn(){
 enabled=true;
 const id=await schedule();
 storeSchedule(id);
}
export function optOut(){
 enabled=false;
 revokeSchedule();
}
