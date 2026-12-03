40203a: call 0x402bd0 <valid_u32_fields> // 校验输入是否合法
402068: mov  %r12,%rdi                   // 把 challenge 作为第一个参数传入 (rdi)
40206b: call 0x401fe0 <p1_compute>       // 调用计算核心函数
402070: cmp  %eax,-0x14(%rbp)            // 将返回值与用户输入的整数比较
402073: sete %al                         // 比较结果相等则通关 (al = 1)