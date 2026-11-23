# 第三十批固定源码审计

基线 23daf8d233a1d3abff5848c792c050ab4356029d，原 Lean 固定提交 40e56bab026552e089d7afcfeff08d2defb9c005。未重新取得原 PDF 对应页。

| 源文件 | blob SHA |
|---|---|
| NoZeroComplex.lean | b8c132fbe9a43bd99443274dc757e14b3debdbde |
| NoZeroComplexOf.lean（接口） | fe15c4fd77fdf6aae9463410d336d7474df5b2b3 |
| ExceptionalZeroBounds/LocalZerosOf.lean | 6ceea149b89e0f760ce1eff5f1af44c17d902125 |
| ExceptionalZeroBounds/NoZeroComplexOf.lean | 12e092452d1f1c2f61d2984c9920565ad34a483a |
| ExceptionalZeroBounds/RealLargeTOf.lean | 76cb19555bd460058740a27f08ff930b75207e0b |
| ExceptionalZeroBounds/RealSmallTOf.lean | 2f0f11dd27e606d907873e5bbb0a89878119c0ba |
| ExceptionalZeroBounds/TrivLogDeriv.lean | f8ba2def2a0ca025c67fd27ab5ce637d3f2b7275 |
| ExceptionalZeroBounds/ZFRDirichletOf.lean | 013d1bfadfd8fab50d27e35434f8f54348401138 |
| FinalSiegel.lean | 0efc2768949c1c9c886f7d3e80cf4f578c26837c |
| ExceptionalZeroBounds/BqCoeff.lean | 69850175cbb7c9999fcca183458a5b96eecf1ca8 |
| ExceptionalZeroBounds/BqEntire.lean | f4bee56c9139b4cc739dc72207b35cad7b0cf44e |
| ExceptionalZeroBounds/BqGrowth.lean | 978ac381a0da5c38eb2b2e96b6dab7be2240c8dd |
| ExceptionalZeroBounds/BqKeyOf.lean | d86e48ac1d6cdcff796aafe0df0f343a85456e6e |
| ExceptionalZeroBounds/IteratedDerivLseriesAlternatingNonneg.lean | 7fb518bd6eeaf32f9b507581df46248dcf22687f |
| ExceptionalZeroBounds/SiegelProductCharacterInequality.lean | 83732d261ed62d989cf5f4ce9f8b9707aedd0ab9 |
| ExceptionalZeroBounds/SiegelOf.lean | 33f269c6c7dddb0b7be3700500ead206a1e809ef |
| ExceptionalZeroBounds/SameCharacterLFunctionOne.lean | 8f3651abe891601989a6dc61e841f0adc94143a5 |

均位于 src/Formalism/LandauZeroFreeBounds/ 下。第103—108章是同数学接口的纸面证明，部分常数和方法与原源码不同，未声称逐 tactic 等价。尤其 ζ 无零域使用去极点局部估计和紧性，Siegel 使用非负 Taylor 截断，非有效性未消失。原 PDF 未重读；全局 GRH 主链、原 Lean 隐式依赖/公理及独立 kernel replay 尚未完整核验。
