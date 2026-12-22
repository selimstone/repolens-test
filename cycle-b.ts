import { functionA } from "./cycle-a";

export function functionB() {
  return "B" + functionA();
}
