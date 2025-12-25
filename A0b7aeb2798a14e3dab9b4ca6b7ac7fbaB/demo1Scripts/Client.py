# -*- coding: utf-8 -*-
from .QuModLibs.Client import *
from .QuModLibs.Math import Vec3
import random

class SpecialWeaponClient:
    """ 特效武器客户端 """

    def __init__(self):
        self.ListenForEvent("OnScriptTickClient", self, self.onTick)

    def onTick(self):
        """ 客户端tick """
        pass

    @AllowCall
    def playEtherealBladeEffect(self, attackedEntityId):
        """ 播放缥缈之刃特效 """
        # 获取实体位置
        entityPos = clientApi.GetEngineCompFactory().CreatePos(attackedEntityId).GetPos()

        # 创建霓虹光效粒子
        self.createNeonParticles(entityPos, (0, 1, 1))  # 青色

        # 播放音效
        self.playSound("random.orb", entityPos, 1.0, 1.5)

    @AllowCall
    def playSilverSlayerEffect(self, attackedEntityId):
        """ 播放银弑之刃特效 """
        # 获取实体位置
        entityPos = clientApi.GetEngineCompFactory().CreatePos(attackedEntityId).GetPos()

        # 创建霓虹光效粒子
        self.createNeonParticles(entityPos, (1, 1, 1))  # 白色

        # 播放音效
        self.playSound("random.anvil_land", entityPos, 1.0, 0.8)

    def createNeonParticles(self, position, color):
        """ 创建霓虹光效粒子 """
        particleComp = clientApi.GetEngineCompFactory().CreateParticleLevel(clientApi.GetLevelId())

        # 创建多个粒子效果
        for i in range(20):
            offset = Vec3(
                random.uniform(-1, 1),
                random.uniform(0, 2),
                random.uniform(-1, 1)
            )
            particlePos = Vec3(position[0], position[1], position[2]) + offset

            # 使用不同的粒子类型创建霓虹效果
            particleComp.SpawnParticle(
                "minecraft:electric_spark_particle",  # 电火花粒子
                particlePos.toList(),
                (0, 0.1, 0),  # 轻微向上运动
                20  # 持续时间
            )

    def playSound(self, soundName, position, volume, pitch):
        """ 播放音效 """
        audioComp = clientApi.GetEngineCompFactory().CreateAudio(clientApi.GetLevelId())
        audioComp.PlaySound(soundName, position, volume, pitch)

# 创建客户端实例
specialWeaponClient = SpecialWeaponClient()
