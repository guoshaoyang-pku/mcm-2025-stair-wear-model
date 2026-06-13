**Abstract**



Historic stairs, such as those on the Great Wall and the Leaning Tower of Pisa, often develop wear-induced depressions from prolonged use. These wear patterns contain valuable historical and human activity information. This paper presents three core models to assist archaeologists in inferring stair usage frequency, duration, and walking patterns (e.g., bidirectional walking, side-by-side walking, or collective walking) through tread wear analysis.



First, utilizing Archard’s wear equation, we establish a proportional relationship between wear volume and footfall count. By measuring the wear volume and considering material properties, we accurately estimate the total number of footfalls, providing a solid foundation for quantitative historical analysis.



Second, we model the two-dimensional wear distribution as the convolution of footstep probability distribution with a Gaussian single-footstep wear kernel, distinguishing between ascending and descending impacts. Applying regularized deconvolution methods, we reliably recover the footfall distribution from measured wear patterns, enhancing wear analysis precision.



Finally, integrating molecular dynamics-based crowd simulations, we model various pedestrian flow patterns (such as bidirectional, right-hand, and side-by-side walking) using different forces and parameters. The simulations reveal distinct phases in tread distribution, uncovering the relationship between pedestrian flow patterns and stair wear. This aids in understanding stair usage and estimating pedestrian traffic.



Through these models, archaeologists can correlate tread wear data with historical records, using wear volume as a statistical measure for hypothesis testing. This method validates assumptions about building age, user counts, and directional preferences, while identifying potential repairs or renovations. Although primarily applied to stone stairs, our theoretical framework is also applicable to wooden and other material stairs, offering new methodologies for future archaeological research on ancient buildings and urban relics.



稍微啰嗦一点的版本

**Abstract**



Historic stairs, such as those on the Great Wall and the Leaning Tower of Pisa, often develop wear-induced depressions due to prolonged use. These wear patterns contain abundant historical and human activity information. This paper presents three core models aimed at assisting archaeologists in inferring the usage frequency, duration, and walking patterns (e.g., bidirectional walking, side-by-side walking, or collective walking) of stairs by analyzing the morphology of tread wear.



First, we establish a model that relates wear volume to footfall count based on Archard’s wear equation. By measuring the wear volume of stair treads and considering material properties, we can accurately estimate the total number of footfalls. This simple yet effective relationship provides a solid foundation for quantitative analysis, demonstrating the potential application of mathematical models in historical research.



Second, we posit that the two-dimensional wear distribution is the convolution of the footstep probability distribution with a single-footstep wear kernel, which can be modeled as a Gaussian distribution and differentiated between ascending and descending impacts. Using regularized deconvolution methods, we reliably recover the footfall location distribution in noisy environments. This approach not only enhances the precision of wear analysis but also offers effective mathematical tools for the inversion of complex data.



Finally, by integrating crowd simulations based on molecular dynamics, we model different pedestrian flow patterns (such as bidirectional walking, right-hand walking, and side-by-side walking) using various forces and parameters. The simulations reveal distinct “phases” in the tread distribution, thereby uncovering the correspondence between pedestrian flow patterns and stair wear. This not only aids in understanding how stairs were used but also provides crucial insights for estimating pedestrian traffic, showcasing the innovative application of interdisciplinary methods in mathematical modeling.



Through these three models, archaeologists can integrate tread wear data with other historical records, using wear volume as a statistical measure for hypothesis testing. This method not only validates assumptions regarding the building’s age, user count, and directional preferences but also identifies potential repairs or renovations. Although our approach primarily targets stone stairs, its theoretical framework is equally applicable to wooden or other material stairs, offering new methodologies and perspectives for future archaeological research on ancient buildings and urban relics.


中文

请把下面的摘要翻译成专业，精确的英文。请注意专业和精确是所有涉及数学建模的名词要专业精确，而描述的语句要尽量平实通俗。除了第一段尽量使用逻辑简单肯定的短句。



摘要



历史悠久的楼梯，如长城和比萨斜塔，常因长期使用而形成磨损凹陷。这些磨损蕴含着丰富的历史信息和人类活动信息。本文提出了三个核心模型，旨在通过分析台阶磨损的形态，帮助考古学家推断楼梯的使用频率，使用时长和上面的人走路的方式（如是否双向行走、侧旁行走或集体行走）。



首先，我们基于Archard磨损方程，建立了磨损体积与踩踏量成正比的关系模型。通过测量台阶的磨损体积并结合材料特性，可以准确估算总踩踏次数。这一简单而有效的关系为定量分析提供了坚实基础，展示了数学模型在历史研究中的应用潜力。



其次，我们认为磨损的二维分布是脚印概率分布与单次脚印磨损核的卷积，而单次脚印磨损核可以建模为高斯分布，并且能够区分上下楼的影响。通过正则化反卷积方法，我们能够在噪声环境下可靠地恢复出踩踏位置分布。这一方法不仅提升了磨损分析的精确性，还为复杂数据的反演提供了有效的数学工具。



最后，结合基于分子动力学的人群模拟，我们将不同的人流模式（如是否双向行走、侧旁行走或集体行走）建模为若干种力和参数。人流模拟展示了踩踏分布中若干独特的“相”，从而揭示了人流模式与台阶磨损之间的对应关系。这不仅帮助我们理解了楼梯的使用方式，还为推断人流量提供了重要依据，展示了跨学科方法在数学建模中的创新应用。



通过这三个模型，考古学家可以将台阶磨损数据与其他历史记录相结合，利用磨损量作为统计量进行假设检验。这一方法不仅验证了建筑年代、使用人数和行走方向偏好的合理性，还能够识别潜在的修缮或翻新痕迹。尽管本文的方法主要针对石质台阶，但其理论框架同样适用于木质或其他材料的台阶，为未来古建筑和城市遗迹的考古研究提供了新的方法和视角。



要求：

请帮我编辑一段summary。我觉得现在的summary没有体现出我们的亮点和专业性。



我们是数学建模比赛。

我们有3个核心观点

1. 磨损凹陷体积正比于踩踏量。磨损由Archard方程控制，简单的关系可以导出准确的结果。
2. 磨损分布是脚印关于踩踏分布的卷积。脚印可以建模为高斯分布，据此可以反卷积推测出踩踏分布；踩踏分布通常也可以建模为双高斯分布。
3. 不同的人流量，和行走方式（比如人们是否集体行走，双向行走还是单向行走，是否存在并肩行走）和台阶宽度会导致人流flow pattern产生不同的相，踩踏分布也会产生对应的相。本文通过基于分子动力学的人群模拟实现了。我们可以据此得到人流量、行走方式与磨损分布的对应关系。