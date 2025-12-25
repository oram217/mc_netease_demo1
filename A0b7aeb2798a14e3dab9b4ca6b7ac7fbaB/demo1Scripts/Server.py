# -*- coding: utf-8 -*-
from .QuModLibs.Server import *
from .QuModLibs.Modules.Items.Server import BaseItemService
from .QuModLibs.Math import Vec3
import random

class SpecialWeaponService(BaseItemService):
    """ 特效武器服务 """

    ETHEREAL_BLADE = "demo1:ethereal_blade"
    SILVER_SLAYER = "demo1:silver_slayer"

    def __init__(self):
        BaseItemService.__init__(self)
        self.ListenForEvent("OnPlayerAttackEntityEvent", self, self.onPlayerAttack)
        self.ListenForEvent("OnPlayerChatEvent", self, self.onPlayerChat)

    def onPlayerAttack(self, args):
        """ 玩家攻击实体事件 """
        playerId = args["playerId"]
        attackedEntityId = args["attackedEntityId"]
        weaponItem = self.getPlayerHandItem(playerId)

        if weaponItem.empty:
            return

        # 检查是否是特效武器
        if weaponItem.newItemName == self.ETHEREAL_BLADE:
            self.handleEtherealBladeAttack(playerId, attackedEntityId, weaponItem)
        elif weaponItem.newItemName == self.SILVER_SLAYER:
            self.handleSilverSlayerAttack(playerId, attackedEntityId, weaponItem)

    def handleEtherealBladeAttack(self, playerId, attackedEntityId, weaponItem):
        """ 处理缥缈之刃攻击 """
        # 获取玩家位置
        playerPos = serverApi.GetEngineCompFactory().CreatePos(playerId).GetPos()

        # 根据锋利附魔调整基础概率
        sharpnessLevel = self.getEnchantmentLevel(weaponItem, 9)  # EnchantType.WeaponDamage
        baseProb = 0.3 + sharpnessLevel * 0.05  # 基础30% + 锋利等级*5%

        # 雷击效果
        if random.random() < min(baseProb, 0.8):  # 最高80%
            self.strikeLightning(attackedEntityId)

        # 瞬移效果
        if random.random() < min(0.2 + sharpnessLevel * 0.03, 0.5):  # 最高50%
            self.teleportBehindEntity(playerId, attackedEntityId)

        # 范围伤害
        if random.random() < min(0.25 + sharpnessLevel * 0.04, 0.6):  # 最高60%
            damage = 4 + sharpnessLevel
            self.areaDamage(attackedEntityId, 3.0, damage)

        # 触发客户端特效
        self.Call(playerId, "playEtherealBladeEffect", attackedEntityId)

    def handleSilverSlayerAttack(self, playerId, attackedEntityId, weaponItem):
        """ 处理银弑之刃攻击 """
        # 获取玩家位置
        playerPos = serverApi.GetEngineCompFactory().CreatePos(playerId).GetPos()

        # 根据锋利附魔调整基础概率
        sharpnessLevel = self.getEnchantmentLevel(weaponItem, 9)  # EnchantType.WeaponDamage
        baseProb = 0.4 + sharpnessLevel * 0.06  # 基础40% + 锋利等级*6%

        # 雷击效果
        if random.random() < min(baseProb, 0.9):  # 最高90%
            self.strikeLightning(attackedEntityId)

        # 瞬移效果
        if random.random() < min(0.3 + sharpnessLevel * 0.04, 0.6):  # 最高60%
            self.teleportBehindEntity(playerId, attackedEntityId)

        # 范围伤害
        if random.random() < min(0.35 + sharpnessLevel * 0.05, 0.7):  # 最高70%
            damage = 6 + sharpnessLevel
            self.areaDamage(attackedEntityId, 4.0, damage)

        # 触发客户端特效
        self.Call(playerId, "playSilverSlayerEffect", attackedEntityId)

    def getEnchantmentLevel(self, itemData, enchId):
        """ 获取物品的附魔等级 """
        if not hasattr(itemData, 'enchantData') or not itemData.enchantData:
            return 0

        for ench in itemData.enchantData:
            if ench.get('id') == enchId:
                return ench.get('lvl', 0)
        return 0

    def strikeLightning(self, entityId):
        """ 召唤雷击 """
        entityPos = serverApi.GetEngineCompFactory().CreatePos(entityId).GetPos()
        # 在实体位置创建雷电实体
        System.CreateEngineEntityByTypeStr("minecraft:lightning_bolt", entityPos, (0, 0), 0)

    def teleportBehindEntity(self, playerId, entityId):
        """ 瞬移到实体身后 """
        playerPosComp = serverApi.GetEngineCompFactory().CreatePos(playerId)
        entityPosComp = serverApi.GetEngineCompFactory().CreatePos(entityId)

        playerPos = playerPosComp.GetPos()
        entityPos = entityPosComp.GetPos()

        # 计算从实体到玩家的方向向量
        direction = Vec3(playerPos[0] - entityPos[0], 0, playerPos[2] - entityPos[2])
        direction = direction.normalize()

        # 计算身后位置（实体身后2格）
        behindPos = Vec3(
            entityPos[0] - direction.x * 2,
            entityPos[1],
            entityPos[2] - direction.z * 2
        )

        # 瞬移玩家
        playerPosComp.SetPos(behindPos.toList())

    def areaDamage(self, centerEntityId, radius, damage):
        """ 范围伤害 """
        centerPos = serverApi.GetEngineCompFactory().CreatePos(centerEntityId).GetPos()

        # 获取范围内的所有实体
        gameComp = serverApi.GetEngineCompFactory().CreateGame(levelId)
        entities = gameComp.GetEntitiesAround(centerEntityId, radius, {})

        for entityId in entities:
            if entityId == centerEntityId:
                continue

            # 检查是否是敌对实体
            entityType = serverApi.GetEngineCompFactory().CreateAttr(entityId).GetEntityType()
            if entityType in ["minecraft:zombie", "minecraft:skeleton", "minecraft:creeper", "minecraft:spider"]:
                # 对敌对实体造成伤害
                damageComp = serverApi.GetEngineCompFactory().CreateHurt(entityId)
                damageComp.Hurt(damage, "fatal", playerId, None, False)

    @AllowCall
    def giveSpecialWeapon(self, playerId, weaponType):
        """ 给予玩家特效武器 """
        if weaponType == "ethereal_blade":
            itemData = self.createItemData(self.ETHEREAL_BLADE, 1, 0)
        elif weaponType == "silver_slayer":
            itemData = self.createItemData(self.SILVER_SLAYER, 1, 0)
        else:
            return

        self.setPlayerHandItem(playerId, itemData)

    def onPlayerChat(self, args):
        """ 处理玩家聊天命令 """
        playerId = args["playerId"]
        message = args["message"]

        if message.startswith("/giveweapon "):
            parts = message.split(" ")
            if len(parts) >= 2:
                weaponType = parts[1]
                if weaponType in ["ethereal_blade", "silver_slayer"]:
                    self.giveSpecialWeapon(playerId, weaponType)
                    # 通知玩家
                    chatComp = serverApi.GetEngineCompFactory().CreateMsg(playerId)
                    chatComp.NotifyOneMessage(playerId, f"已获得 {weaponType}!", "chat")

# 创建服务实例
specialWeaponService = SpecialWeaponService()
