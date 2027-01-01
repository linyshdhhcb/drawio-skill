# synchronized 源码对照 · OpenJDK 8u402-b06

固定提交 d4b472ff937883b62f26a39c9ddf72f07f9dfff8。按 x86-64 模板解释器正常执行路径讲解。未逐条展开 JIT 锁消除与粗化、RTM、异常处理、JVMTI、线程挂起和不同平台的汇编实现。图中 R、I 是阅读跳转标记。各页对应同目录下 sync8-01 至 sync8-05。

- 图 01　进入与退出的汇编快路径　[interp_masm_x86_64.cpp L691–835](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/cpu/x86/vm/interp_masm_x86_64.cpp#L691-L835)
- 图 01　解释器转运行时　[interpreterRuntime.cpp L620–635](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/interpreter/interpreterRuntime.cpp#L620-L635)
- 图 01　对象头位型与膨胀哨兵　[markOop.hpp L150–228](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/oops/markOop.hpp#L150-L228)
- 图 01　运行时加锁、解锁、重入　[synchronizer.cpp L169–265](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/synchronizer.cpp#L169-L265)
- 图 02　偏向检查与 CAS　[macroAssembler_x86.cpp L1060–1284](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/cpu/x86/vm/macroAssembler_x86.cpp#L1060-L1284)
- 图 02　单次撤销与栈记录还原　[biasedLocking.cpp L149–263](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/biasedLocking.cpp#L149-L263)
- 图 02　按类计数、衰减、批量处理　[biasedLocking.cpp L278–441](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/biasedLocking.cpp#L278-L441)
- 图 02　运行时撤销与重偏向　[biasedLocking.cpp L554–671](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/biasedLocking.cpp#L554-L671)
- 图 02　默认参数　[globals.hpp L1284–1302](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/globals.hpp#L1284-L1302)
- 图 03　膨胀与发布　[synchronizer.cpp L1249–1446](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/synchronizer.cpp#L1249-L1446)
- 图 03　监视器进入　[objectMonitor.cpp L321–376](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L321-L376)
- 图 03　自旋、竞争队列、挂起和重试　[objectMonitor.cpp L489–675](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L489-L675)
- 图 04　释放监视器　[objectMonitor.cpp L962–1060](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L962-L1060)
- 图 04　wait 和 notify　[objectMonitor.cpp L1471–1770](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L1471-L1770)
- 图 04　JNI 与等待通知入口　[synchronizer.cpp L319–454](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/synchronizer.cpp#L319-L454)
- 图 04　身份哈希　[synchronizer.cpp L626–731](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/synchronizer.cpp#L626-L731)
- 图 04　安全点回收　[synchronizer.cpp L1489–1573](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/synchronizer.cpp#L1489-L1573)

- 图 05 [释放与再检查](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L1007-L1060) · [选定后继、释放与唤醒](https://github.com/openjdk/jdk8u/blob/d4b472ff937883b62f26a39c9ddf72f07f9dfff8/hotspot/src/share/vm/runtime/objectMonitor.cpp#L1333-L1364)

图 04 运行时出口经过 monitorexit → slow_exit → fast_exit。图 05 为源码推演，非实测日志。