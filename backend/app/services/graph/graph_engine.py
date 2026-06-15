from typing import Dict, List
from app.database.neo4j import neo4j


class BehaviorGraphEngine:
    def __init__(self):
        pass

    async def create_behavior_graph(self, apk_id: str, static_analysis: Dict, dynamic_analysis: Dict) -> Dict:
        """
        Create behavior graph in Neo4j from analysis results.
        """
        try:
            session = await neo4j.get_session()
            
            # Clear existing graph for this APK
            await self._clear_apk_graph(session, apk_id)
            
            # Create APK node
            await self._create_apk_node(session, apk_id)
            
            # Create permission nodes
            await self._create_permission_nodes(session, apk_id, static_analysis)
            
            # Create API nodes
            await self._create_api_nodes(session, apk_id, static_analysis)
            
            # Create runtime event nodes
            await self._create_runtime_event_nodes(session, apk_id, dynamic_analysis)
            
            # Create relationships
            await self._create_relationships(session, apk_id, static_analysis, dynamic_analysis)
            
            # Find attack paths
            attack_paths = await self._find_attack_paths(session, apk_id)
            
            await session.close()
            
            return {
                "apk_id": apk_id,
                "nodes_created": True,
                "relationships_created": True,
                "attack_paths": attack_paths
            }
            
        except Exception as e:
            print(f"Behavior graph creation error: {e}")
            return {"apk_id": apk_id, "error": str(e)}

    async def _clear_apk_graph(self, session, apk_id: str):
        """
        Clear existing graph for APK.
        """
        query = """
        MATCH (n {apk_id: $apk_id})
        DETACH DELETE n
        """
        await session.run(query, apk_id=apk_id)

    async def _create_apk_node(self, session, apk_id: str):
        """
        Create APK node.
        """
        query = """
        CREATE (a:APK {apk_id: $apk_id})
        """
        await session.run(query, apk_id=apk_id)

    async def _create_permission_nodes(self, session, apk_id: str, static_analysis: Dict):
        """
        Create permission nodes and relationships.
        """
        permissions = static_analysis.get("permissions", [])
        
        for permission in permissions:
            query = """
            MERGE (p:Permission {name: $permission})
            WITH p
            MATCH (a:APK {apk_id: $apk_id})
            MERGE (a)-[:REQUESTS]->(p)
            """
            await session.run(query, permission=permission, apk_id=apk_id)

    async def _create_api_nodes(self, session, apk_id: str, static_analysis: Dict):
        """
        Create API nodes and relationships.
        """
        dangerous_apis = static_analysis.get("dangerous_apis", [])
        
        for api in dangerous_apis:
            query = """
            MERGE (api:API {name: $api})
            WITH api
            MATCH (a:APK {apk_id: $apk_id})
            MERGE (a)-[:USES]->(api)
            """
            await session.run(query, api=api, apk_id=apk_id)

    async def _create_runtime_event_nodes(self, session, apk_id: str, dynamic_analysis: Dict):
        """
        Create runtime event nodes and relationships.
        """
        behavior_events = dynamic_analysis.get("behavior_events", [])
        
        for event in behavior_events:
            query = """
            MERGE (e:RuntimeEvent {
                apk_id: $apk_id,
                event_type: $event_type,
                timestamp: $timestamp
            })
            WITH e
            MATCH (a:APK {apk_id: $apk_id})
            MERGE (a)-[:TRIGGERS]->(e)
            """
            await session.run(
                query,
                apk_id=apk_id,
                event_type=event.get("event_type"),
                timestamp=event.get("timestamp")
            )

    async def _create_relationships(self, session, apk_id: str, static_analysis: Dict, dynamic_analysis: Dict):
        """
        Create additional relationships between nodes.
        """
        # Connect permissions to APIs
        permissions = static_analysis.get("permissions", [])
        dangerous_apis = static_analysis.get("dangerous_apis", [])
        
        for permission in permissions:
            for api in dangerous_apis:
                query = """
                MATCH (p:Permission {name: $permission})
                MATCH (a:API {name: $api})
                MERGE (p)-[:ENABLES]->(a)
                """
                await session.run(query, permission=permission, api=api)

    async def _find_attack_paths(self, session, apk_id: str) -> List[Dict]:
        """
        Find attack paths in the behavior graph.
        """
        # Find OTP theft path
        otp_query = """
        MATCH path = (a:APK {apk_id: $apk_id})-[:REQUESTS]->(p:Permission)
        WHERE p.name CONTAINS 'SMS'
        RETURN path
        """
        result = await session.run(otp_query, apk_id=apk_id)
        otp_paths = [record.data() async for record in result]
        
        # Find credential theft path
        credential_query = """
        MATCH path = (a:APK {apk_id: $apk_id})-[:USES]->(api:API)
        WHERE api.name CONTAINS 'Accessibility'
        RETURN path
        """
        result = await session.run(credential_query, apk_id=apk_id)
        credential_paths = [record.data() async for record in result]
        
        attack_paths = {
            "otp_theft_paths": len(otp_paths),
            "credential_theft_paths": len(credential_paths)
        }
        
        return attack_paths

    async def query_graph(self, apk_id: str, query_type: str) -> Dict:
        """
        Query the behavior graph for specific patterns.
        """
        try:
            session = await neo4j.get_session()
            
            if query_type == "otp_theft":
                return await self._query_otp_theft(session, apk_id)
            elif query_type == "credential_theft":
                return await self._query_credential_theft(session, apk_id)
            elif query_type == "accessibility_abuse":
                return await self._query_accessibility_abuse(session, apk_id)
            else:
                return {"error": "Unknown query type"}
                
        except Exception as e:
            print(f"Graph query error: {e}")
            return {"error": str(e)}

    async def _query_otp_theft(self, session, apk_id: str) -> Dict:
        """
        Query for OTP theft patterns.
        """
        query = """
        MATCH (a:APK {apk_id: $apk_id})-[:REQUESTS]->(p:Permission)
        WHERE p.name CONTAINS 'SMS'
        MATCH (a)-[:TRIGGERS]->(e:RuntimeEvent)
        WHERE e.event_type CONTAINS 'sms'
        RETURN p, e
        """
        result = await session.run(query, apk_id=apk_id)
        records = [record.data() async for record in result]
        
        return {
            "query_type": "otp_theft",
            "results": records,
            "count": len(records)
        }

    async def _query_credential_theft(self, session, apk_id: str) -> Dict:
        """
        Query for credential theft patterns.
        """
        query = """
        MATCH (a:APK {apk_id: $apk_id})-[:USES]->(api:API)
        WHERE api.name CONTAINS 'Accessibility'
        MATCH (a)-[:TRIGGERS]->(e:RuntimeEvent)
        WHERE e.event_type CONTAINS 'accessibility'
        RETURN api, e
        """
        result = await session.run(query, apk_id=apk_id)
        records = [record.data() async for record in result]
        
        return {
            "query_type": "credential_theft",
            "results": records,
            "count": len(records)
        }

    async def _query_accessibility_abuse(self, session, apk_id: str) -> Dict:
        """
        Query for accessibility abuse patterns.
        """
        query = """
        MATCH (a:APK {apk_id: $apk_id})-[:TRIGGERS]->(e:RuntimeEvent)
        WHERE e.event_type CONTAINS 'accessibility'
        RETURN e
        ORDER BY e.timestamp
        """
        result = await session.run(query, apk_id=apk_id)
        records = [record.data() async for record in result]
        
        return {
            "query_type": "accessibility_abuse",
            "results": records,
            "count": len(records)
        }


graph_engine = BehaviorGraphEngine()
