import { functionB } from "./cycle-b";

export function functionA() {
  return "A" + functionB();
}
