import SmallElimination
import SmallChunk2_0
import SmallChunk2_28
import SmallChunk2_56
import SmallChunk2_84
import SmallChunk2_101
import SmallChunk2_120
import SmallChunk2_130
import SmallChunk2_142
import SmallChunk2_150
import SmallChunk2_157
import SmallChunk2_162
import SmallChunk3_0
import SmallChunk3_16
import SmallChunk3_31
import SmallChunk3_43
import SmallChunk3_50
import SmallChunk3_61
import SmallChunk3_72
import SmallChunk3_83
import SmallChunk3_89
import SmallChunk3_95
import SmallChunk3_101
import SmallChunk3_108
import SmallChunk3_114
import SmallChunk3_119
import SmallChunk3_122
import SmallChunk3_127
import SmallChunk3_130
import SmallChunk3_134
import SmallChunk3_139
import SmallChunk3_143
import SmallChunk3_145
import SmallChunk3_149
import SmallChunk3_151
import SmallChunk3_154
import SmallChunk3_157
import SmallChunk3_159
import SmallChunk3_161
import SmallChunk3_163

/-! Coverage of every small word in the two shifted torsion families. -/

namespace EffectiveHeights.RankOne.SmallShifted

theorem small_word_count : smallWords.length = 164 := by
  decide +kernel

private theorem two_prefix (w : Word) (hw : w ∈ smallWords.take 164) :
    Covers 2 w := by
  revert w hw
  refine covers_take_add ?_ Chunk2_162.checked
  refine covers_take_add ?_ Chunk2_157.checked
  refine covers_take_add ?_ Chunk2_150.checked
  refine covers_take_add ?_ Chunk2_142.checked
  refine covers_take_add ?_ Chunk2_130.checked
  refine covers_take_add ?_ Chunk2_120.checked
  refine covers_take_add ?_ Chunk2_101.checked
  refine covers_take_add ?_ Chunk2_84.checked
  refine covers_take_add ?_ Chunk2_56.checked
  refine covers_take_add ?_ Chunk2_28.checked
  refine covers_take_add ?_ Chunk2_0.checked
  simp

theorem covers_two (w : Word) (hw : w ∈ smallWords) : Covers 2 w := by
  apply two_prefix
  simpa only [← small_word_count,List.take_length] using hw

private theorem three_prefix (w : Word) (hw : w ∈ smallWords.take 164) :
    Covers 3 w := by
  revert w hw
  refine covers_take_add ?_ Chunk3_163.checked
  refine covers_take_add ?_ Chunk3_161.checked
  refine covers_take_add ?_ Chunk3_159.checked
  refine covers_take_add ?_ Chunk3_157.checked
  refine covers_take_add ?_ Chunk3_154.checked
  refine covers_take_add ?_ Chunk3_151.checked
  refine covers_take_add ?_ Chunk3_149.checked
  refine covers_take_add ?_ Chunk3_145.checked
  refine covers_take_add ?_ Chunk3_143.checked
  refine covers_take_add ?_ Chunk3_139.checked
  refine covers_take_add ?_ Chunk3_134.checked
  refine covers_take_add ?_ Chunk3_130.checked
  refine covers_take_add ?_ Chunk3_127.checked
  refine covers_take_add ?_ Chunk3_122.checked
  refine covers_take_add ?_ Chunk3_119.checked
  refine covers_take_add ?_ Chunk3_114.checked
  refine covers_take_add ?_ Chunk3_108.checked
  refine covers_take_add ?_ Chunk3_101.checked
  refine covers_take_add ?_ Chunk3_95.checked
  refine covers_take_add ?_ Chunk3_89.checked
  refine covers_take_add ?_ Chunk3_83.checked
  refine covers_take_add ?_ Chunk3_72.checked
  refine covers_take_add ?_ Chunk3_61.checked
  refine covers_take_add ?_ Chunk3_50.checked
  refine covers_take_add ?_ Chunk3_43.checked
  refine covers_take_add ?_ Chunk3_31.checked
  refine covers_take_add ?_ Chunk3_16.checked
  refine covers_take_add ?_ Chunk3_0.checked
  simp

theorem covers_three (w : Word) (hw : w ∈ smallWords) : Covers 3 w := by
  apply three_prefix
  simpa only [← small_word_count,List.take_length] using hw

/-- The arithmetic excludes every shifted presentation of index at most six
once the three offsets are in one of the rational torsion families. -/
theorem smallShifted_proved {L : Line} (P : CyclicPresentation L)
    (hw : P.word ∈ certifiedWords) (hindex : wordIndex P.word ≤ 6)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OffsetFamily L P) : False := by
  have hm := certified_small_word hw hindex
  rcases hfam with hz | htwo | hthree
  · obtain ⟨i,hi⟩ := hshift
    exact hi (hz i)
  · exact exclude_two P hindex hshift htwo (covers_two _ hm)
  · exact exclude_three P hindex hshift hthree (covers_three _ hm)

#print axioms covers_two
#print axioms covers_three
#print axioms smallShifted_proved

end EffectiveHeights.RankOne.SmallShifted
