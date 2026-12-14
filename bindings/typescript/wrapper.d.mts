export interface Wrapper { add(a: number, b: number): number }
export declare function loadWrapper(bytes: BufferSource): Promise<Readonly<Wrapper>>;
