import {loadWrapper,type Wrapper} from "../bindings/javascript/wrapper.mjs";
const smoke=(bytes:BufferSource):Promise<Readonly<Wrapper>>=>loadWrapper(bytes);
void smoke;
// @ts-expect-error only bytes allowed
void loadWrapper("not bytes");
